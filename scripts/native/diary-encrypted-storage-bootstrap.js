(function () {
  'use strict';
  if (window.__diaryEncryptedStorageInstalled) return;
  var bridge = window.DiaryNativeEncryptedStorage;
  // The same HTML also supports ordinary browser/PWA use. Only native Android
  // receives this document-start bridge; without it, leave browser storage alone.
  if (!bridge) return;

  function result(raw, operation) {
    var value;
    try { value = JSON.parse(String(raw || '{}')); }
    catch (_) { throw new Error('Encrypted Diary storage returned an invalid result: ' + operation); }
    if (!value || value.ok !== true) throw new Error((value && value.error) || ('Encrypted Diary storage failed: ' + operation));
    return value;
  }

  function installLocalStorage() {
    var legacy = window.localStorage;
    result(bridge.initialize(), 'initialize');
    var pairs = [];
    for (var i = 0; i < legacy.length; i++) {
      var key = legacy.key(i);
      if (key !== null) pairs.push({ key: String(key), value: String(legacy.getItem(key)) });
    }
    result(bridge.importLocalStorage(JSON.stringify(pairs)), 'migrate localStorage');
    for (var j = 0; j < pairs.length; j++) {
      var check = result(bridge.getItem(pairs[j].key), 'verify localStorage');
      if (!check.found || check.value !== pairs[j].value) throw new Error('Diary local data verification mismatch');
    }

    var storageTarget = Object.create(window.Storage ? Storage.prototype : Object.prototype);
    var storage = new Proxy(storageTarget, {
      get: function (_, property) {
        if (property === 'length') return result(bridge.length(), 'read localStorage length').value;
        if (property === 'getItem') return function (key) { var r = result(bridge.getItem(String(key)), 'getItem'); return r.found ? r.value : null; };
        if (property === 'setItem') return function (key, value) { result(bridge.setItem(String(key), String(value)), 'setItem'); };
        if (property === 'removeItem') return function (key) { result(bridge.removeItem(String(key)), 'removeItem'); };
        if (property === 'clear') return function () { result(bridge.clear(), 'clear'); };
        if (property === 'key') return function (index) { return result(bridge.keyAt(Number(index)), 'key').value; };
        if (property === Symbol.toStringTag) return 'Storage';
        if (property === 'toString') return function () { return '[object Storage]'; };
        if (property === 'valueOf') return function () { return storage; };
        if (typeof property === 'symbol') return undefined;
        var r = result(bridge.getItem(String(property)), 'property read');
        return r.found ? r.value : undefined;
      },
      set: function (_, property, value) {
        if (typeof property === 'symbol' || property === 'length') return false;
        result(bridge.setItem(String(property), String(value)), 'property write');
        return true;
      },
      deleteProperty: function (_, property) {
        if (typeof property === 'symbol' || property === 'length') return false;
        result(bridge.removeItem(String(property)), 'property delete');
        return true;
      },
      ownKeys: function () { return result(bridge.keys(), 'enumerate localStorage').keys; },
      getOwnPropertyDescriptor: function (_, property) {
        if (typeof property === 'symbol') return undefined;
        var r = result(bridge.getItem(String(property)), 'enumerate localStorage value');
        return r.found ? { configurable: true, enumerable: true, writable: true, value: r.value } : undefined;
      },
      defineProperty: function (_, property, descriptor) {
        if (typeof property === 'symbol' || property === 'length' || !Object.prototype.hasOwnProperty.call(descriptor, 'value')) return false;
        result(bridge.setItem(String(property), String(descriptor.value)), 'define localStorage property');
        return true;
      }
    });

    Object.defineProperty(window, 'localStorage', {
      configurable: false,
      enumerable: true,
      get: function () { return storage; }
    });
    if (window.localStorage !== storage) throw new Error('Could not install encrypted localStorage');
    legacy.clear();
    if (legacy.length !== 0) throw new Error('Legacy localStorage could not be cleared after verified migration');
    window.__diaryEncryptedStorageInstalled = true;
    window.__diaryEncryptedStorageNative = true;
    window.__diaryEncryptedStorageReady = Promise.resolve(true);
  }

  function readBlob(blob) {
    return new Promise(function (resolve, reject) {
      var reader = new FileReader();
      reader.onload = function () { resolve(String(reader.result || '').split(',')[1] || ''); };
      reader.onerror = function () { reject(reader.error || new Error('Diary attachment migration read failed')); };
      reader.readAsDataURL(blob);
    });
  }

  async function pack(value, seen) {
    if (value === null || value === undefined || typeof value !== 'object') return value;
    if (typeof File !== 'undefined' && value instanceof File) {
      return { __diaryEncryptedType: 'File', name: value.name, lastModified: value.lastModified, mime: value.type || '', data: await readBlob(value) };
    }
    if (typeof Blob !== 'undefined' && value instanceof Blob) {
      return { __diaryEncryptedType: 'Blob', mime: value.type || '', data: await readBlob(value) };
    }
    if (value instanceof Date) return { __diaryEncryptedType: 'Date', value: value.toISOString() };
    if (value instanceof ArrayBuffer) {
      var bytes = new Uint8Array(value), binary = '';
      for (var i = 0; i < bytes.length; i += 0x8000) binary += String.fromCharCode.apply(null, bytes.subarray(i, Math.min(i + 0x8000, bytes.length)));
      return { __diaryEncryptedType: 'ArrayBuffer', data: btoa(binary) };
    }
    if (ArrayBuffer.isView(value)) {
      var viewBytes = new Uint8Array(value.buffer, value.byteOffset, value.byteLength), viewBinary = '';
      for (var j = 0; j < viewBytes.length; j += 0x8000) viewBinary += String.fromCharCode.apply(null, viewBytes.subarray(j, Math.min(j + 0x8000, viewBytes.length)));
      return { __diaryEncryptedType: 'TypedArray', name: value.constructor.name, data: btoa(viewBinary) };
    }
    seen = seen || new WeakSet();
    if (seen.has(value)) throw new Error('Cyclic Diary record cannot be safely migrated');
    seen.add(value);
    var output;
    if (Array.isArray(value)) {
      output = [];
      for (var k = 0; k < value.length; k++) output.push(await pack(value[k], seen));
    } else {
      output = {};
      var keys = Object.keys(value);
      for (var n = 0; n < keys.length; n++) output[keys[n]] = await pack(value[keys[n]], seen);
    }
    seen.delete(value);
    return output;
  }

  function bytesFromBase64(value) {
    var binary = atob(value || ''), bytes = new Uint8Array(binary.length);
    for (var i = 0; i < binary.length; i++) bytes[i] = binary.charCodeAt(i);
    return bytes;
  }

  function unpack(value) {
    if (value === null || value === undefined || typeof value !== 'object') return value;
    if (value.__diaryEncryptedType === 'Blob') return new Blob([bytesFromBase64(value.data)], { type: value.mime || '' });
    if (value.__diaryEncryptedType === 'File') return new File([bytesFromBase64(value.data)], value.name || 'diary-file', { type: value.mime || '', lastModified: Number(value.lastModified) || Date.now() });
    if (value.__diaryEncryptedType === 'Date') return new Date(value.value);
    if (value.__diaryEncryptedType === 'ArrayBuffer') return bytesFromBase64(value.data).buffer;
    if (value.__diaryEncryptedType === 'TypedArray') {
      var bytes = bytesFromBase64(value.data);
      var constructors = { Uint8Array: Uint8Array, Int8Array: Int8Array, Uint16Array: Uint16Array, Int16Array: Int16Array, Uint32Array: Uint32Array, Int32Array: Int32Array, Float32Array: Float32Array, Float64Array: Float64Array };
      var Ctor = constructors[value.name] || Uint8Array;
      return new Ctor(bytes.buffer);
    }
    if (Array.isArray(value)) return value.map(unpack);
    var output = {};
    Object.keys(value).forEach(function (key) { output[key] = unpack(value[key]); });
    return output;
  }

  function readLegacyDatabase(database, storeName) {
    return new Promise(function (resolve, reject) {
      var request, created = false;
      try { request = indexedDB.open(database); } catch (error) { reject(error); return; }
      request.onupgradeneeded = function () { created = true; };
      request.onerror = function () { reject(request.error || new Error('Could not open existing Diary data')); };
      request.onblocked = function () { reject(new Error('Existing Diary data is busy; migration was stopped safely')); };
      request.onsuccess = function () {
        var db = request.result;
        if (created || !db.objectStoreNames.contains(storeName)) { db.close(); resolve([]); return; }
        var tx, keyRequest, valueRequest, keys, values, finished = false;
        function fail(error) { if (finished) return; finished = true; try { db.close(); } catch (_) {} reject(error || new Error('Existing Diary data could not be read')); }
        try {
          tx = db.transaction(storeName, 'readonly');
          keyRequest = tx.objectStore(storeName).getAllKeys();
          valueRequest = tx.objectStore(storeName).getAll();
        } catch (error) { fail(error); return; }
        keyRequest.onsuccess = function () { keys = keyRequest.result || []; };
        valueRequest.onsuccess = function () { values = valueRequest.result || []; };
        keyRequest.onerror = function () { fail(keyRequest.error); };
        valueRequest.onerror = function () { fail(valueRequest.error); };
        tx.onabort = function () { fail(tx.error); };
        tx.onerror = function () { fail(tx.error); };
        tx.oncomplete = function () {
          if (finished) return;
          finished = true;
          try { db.close(); } catch (_) {}
          if (!keys || !values || keys.length !== values.length) { reject(new Error('Existing Diary database records could not be verified')); return; }
          resolve(keys.map(function (key, index) { return { key: String(key), value: values[index] }; }));
        };
      };
    });
  }

  function deleteLegacyDatabase(database) {
    return new Promise(function (resolve, reject) {
      var request;
      try { request = indexedDB.deleteDatabase(database); } catch (error) { reject(error); return; }
      request.onsuccess = function () { resolve(true); };
      request.onerror = function () { reject(request.error || new Error('Legacy Diary database could not be removed')); };
      request.onblocked = function () { reject(new Error('Legacy Diary database is still open; encrypted copy was retained safely')); };
    });
  }

  async function migrateDatabase(database, storeName) {
    var marker = result(bridge.isMigrationComplete(database, storeName), 'check migration marker');
    if (!marker.value) {
      var oldEntries = await readLegacyDatabase(database, storeName);
      var batch = [], batchBytes = 2, total = 0;
      async function flushBatch(finalBatch) {
        // Never mark migration complete while importing. A separate native finalizer
        // validates the complete record count before legacy IndexedDB can be deleted.
        result(bridge.importIndexedDbChunk(database, storeName, JSON.stringify(batch), false), 'import existing IndexedDB');
        total += batch.length;
        batch = []; batchBytes = 2;
      }
      for (var i = 0; i < oldEntries.length; i++) {
        var entry = { key: oldEntries[i].key, json: JSON.stringify(await pack(oldEntries[i].value)) };
        var entryBytes = JSON.stringify(entry).length;
        if (batch.length && batchBytes + entryBytes > 12 * 1024 * 1024) await flushBatch(false);
        batch.push(entry); batchBytes += entryBytes;
      }
      await flushBatch(true);
      var imported = result(bridge.getAllIndexedDb(database, storeName), 'verify migrated IndexedDB');
      if ((imported.entries || []).length !== oldEntries.length || total !== oldEntries.length) throw new Error('Existing Diary database record count did not match after encryption');
      var finalized = result(bridge.finalizeIndexedDbMigration(database, storeName, oldEntries.length), 'finalize verified IndexedDB migration');
      if (finalized.complete !== true || Number(finalized.count) !== oldEntries.length) throw new Error('Encrypted Diary migration did not reach its verified completion marker');
    }
    await deleteLegacyDatabase(database);
  }

  try {
    installLocalStorage();
    window.__diaryEncryptedPackValue = function (value) { return pack(value); };
    window.__diaryEncryptedUnpackValue = unpack;
    window.__diaryEncryptedDatabasesReady = migrateDatabase('diary_diary_safety_v1', 'snapshots')
      .then(function () { return migrateDatabase('diary_me_features_v1', 'records'); })
      .catch(function (error) {
        window.__diaryEncryptedStorageError = String(error && error.message || error);
        throw error;
      });
  } catch (error) {
    window.__diaryEncryptedStorageError = String(error && error.message || error);
    try { window.stop(); } catch (_) {}
  }
})();
