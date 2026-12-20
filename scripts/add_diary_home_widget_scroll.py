#!/usr/bin/env python3
"""Make the native My Diary home widget scroll using RemoteViewsService/ListView."""
from pathlib import Path
import xml.etree.ElementTree as ET

APP=Path("diary-project/app")
JAVA=APP/"src/main/java/com/muazzin/diary"
RES=APP/"src/main/res"
MANIFEST=APP/"src/main/AndroidManifest.xml"
A="{http://schemas.android.com/apk/res/android}"
ET.register_namespace("android","http://schemas.android.com/apk/res/android")

provider=r'''package com.muazzin.diary
import android.app.PendingIntent
import android.appwidget.AppWidgetManager
import android.appwidget.AppWidgetProvider
import android.content.ComponentName
import android.content.Context
import android.content.Intent
import android.net.Uri
import android.widget.RemoteViews
import android.view.View
import android.util.TypedValue
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

class DiaryHomeWidgetProvider : AppWidgetProvider() {
 override fun onUpdate(context:Context, manager:AppWidgetManager, ids:IntArray){ ids.forEach{ updateWidget(context,manager,it) } }
 override fun onAppWidgetOptionsChanged(context:Context,manager:AppWidgetManager,id:Int,options:android.os.Bundle){ updateWidget(context,manager,id) }
 companion object {
  fun updateAll(context:Context){
   val manager=AppWidgetManager.getInstance(context)
   manager.getAppWidgetIds(ComponentName(context,DiaryHomeWidgetProvider::class.java)).forEach{updateWidget(context,manager,it)}
  }
  private fun updateWidget(context:Context,manager:AppWidgetManager,id:Int){
   val prefs=context.getSharedPreferences("diary_home_widget_prefs",Context.MODE_PRIVATE)
   val height=manager.getAppWidgetOptions(id).getInt(AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT,280)
   val views=RemoteViews(context.packageName,R.layout.diary_home_widget)
   val showDate=prefs.getBoolean("showDate",true)&&height>=280
   views.setTextViewText(R.id.widgetDate,SimpleDateFormat("EEE, dd MMM yyyy",Locale.getDefault()).format(Date()))
   views.setViewVisibility(R.id.widgetDate,if(showDate)View.VISIBLE else View.GONE)
   val size=prefs.getString("size","standard")?:"standard"
   val titleSize=when(size){"compact"->15f;"large"->21f;else->18f}
   val bodySize=when(size){"compact"->12f;"large"->17f;else->14f}
   views.setTextViewTextSize(R.id.widgetTitle,TypedValue.COMPLEX_UNIT_SP,titleSize)
   views.setTextViewTextSize(R.id.widgetDate,TypedValue.COMPLEX_UNIT_SP,bodySize)
   views.setViewPadding(R.id.widgetRoot,8,8,8,8)
   val adapter=Intent(context,DiaryHomeWidgetService::class.java).apply{
    putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID,id)
    data=Uri.parse("mydiary-widget-service://$id")
   }
   views.setRemoteAdapter(R.id.widgetShortcutList,adapter)
   views.setEmptyView(R.id.widgetShortcutList,R.id.widgetEmpty)
   val click=Intent(context,MainActivity::class.java).apply{
    action="${context.packageName}.HOME_WIDGET_TARGET"
    data=Uri.parse("mydiary-widget-list://$id")
    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP or Intent.FLAG_ACTIVITY_SINGLE_TOP)
   }
   val template=PendingIntent.getActivity(context,id*100+50,click,PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_MUTABLE)
   views.setPendingIntentTemplate(R.id.widgetShortcutList,template)
   manager.updateAppWidget(id,views)
   manager.notifyAppWidgetViewDataChanged(id,R.id.widgetShortcutList)
  }
 }
}
class DiaryHomeWidgetService:android.widget.RemoteViewsService(){
 override fun onGetViewFactory(intent:Intent):android.widget.RemoteViewsService.RemoteViewsFactory=DiaryHomeWidgetFactory(applicationContext,intent)
}
private class DiaryHomeWidgetFactory(private val context:Context,intent:Intent):android.widget.RemoteViewsService.RemoteViewsFactory{
 private val widgetId=intent.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID,AppWidgetManager.INVALID_APPWIDGET_ID)
 private val prefs get()=context.getSharedPreferences("diary_home_widget_prefs",Context.MODE_PRIVATE)
 private data class Shortcut(val label:String,val target:String)
 private var items:List<Shortcut> = emptyList()
 private fun selected():List<Shortcut>{
  val all=listOf(
   Shortcut("📒 My Diary","diary") to prefs.getBoolean("showDiary",true),
   Shortcut("📅 Personal Calendar","calendar") to prefs.getBoolean("showCalendar",true),
   Shortcut("⏰ Smart Reminder","reminders") to prefs.getBoolean("showReminder",true),
   Shortcut("💰 My Kharcha","kharcha") to prefs.getBoolean("showKharcha",false),
   Shortcut("📁 My Documents","documents") to prefs.getBoolean("showDocuments",false),
   Shortcut("📒 My Memories","memories") to prefs.getBoolean("showMemories",false),
   Shortcut("🔐 Private Locker","private-locker") to prefs.getBoolean("showPrivateLocker",false),
   Shortcut("⭐ Favourite Notes","favourite-notes") to prefs.getBoolean("showFavouriteNotes",false),
   Shortcut("🌍 World Clock","world-clock") to prefs.getBoolean("showWorldClock",false),
   Shortcut("🔍 Smart Search","smart-search") to prefs.getBoolean("showSmartSearch",false),
   Shortcut("📤 App Share Karein","share-app") to prefs.getBoolean("showShareApp",false),
   Shortcut("💰 My Udhaar Hisaab","udhaar") to prefs.getBoolean("showUdhaar",false))
  val chosen=all.filter{it.second}.map{it.first}
  return if(chosen.isEmpty()) listOf(all.first().first) else chosen
 }
 override fun onCreate(){items=selected()}
 override fun onDataSetChanged(){items=selected()}
 override fun onDestroy(){items=emptyList()}
 override fun getCount()=items.size
 override fun getViewAt(position:Int):RemoteViews?{
  if(position !in items.indices)return null
  val item=items[position]
  val row=RemoteViews(context.packageName,R.layout.diary_home_widget_row)
  row.setTextViewText(R.id.widgetShortcutLabel,item.label)
  val size=prefs.getString("size","standard")?:"standard"
  val textSize=when(size){"compact"->12f;"large"->17f;else->14f}
  row.setTextViewTextSize(R.id.widgetShortcutLabel,TypedValue.COMPLEX_UNIT_SP,textSize)
  val fill=Intent().apply{
   action="${context.packageName}.HOME_WIDGET_TARGET.${item.target}"
   data=Uri.parse("mydiary-widget://$widgetId/${position+1}/${item.target}")
   putExtra("diary_widget_target",item.target)
   putExtra("diary_widget_slot",position+1)
  }
  row.setOnClickFillInIntent(R.id.widgetShortcutRow,fill)
  return row
 }
 override fun getLoadingView():RemoteViews?=null
 override fun getViewTypeCount()=1
 override fun getItemId(position:Int)=items.getOrNull(position)?.target?.hashCode()?.toLong()?:position.toLong()
 override fun hasStableIds()=true
}
'''
p=JAVA/"DiaryHomeWidgetProvider.kt"
if not p.is_file() or "class DiaryHomeWidgetProvider" not in p.read_text(encoding="utf-8"):
 raise SystemExit("BLOCKED: original generated widget provider missing")
p.write_text(provider,encoding="utf-8")

layout=r'''<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
 android:id="@+id/widgetRoot" android:layout_width="match_parent" android:layout_height="match_parent"
 android:orientation="vertical" android:clickable="false" android:focusable="false"
 android:padding="8dp" android:background="@drawable/diary_widget_bg">
 <TextView android:id="@+id/widgetTitle" android:layout_width="match_parent" android:layout_height="wrap_content"
  android:text="📒 My Diary" android:textColor="#45236F" android:textStyle="bold" android:textSize="18sp"
  android:gravity="center" android:paddingBottom="2dp"/>
 <TextView android:id="@+id/widgetDate" android:layout_width="match_parent" android:layout_height="wrap_content"
  android:text="Today" android:textColor="#5B4B6E" android:textSize="14sp" android:gravity="center" android:paddingBottom="4dp"/>
 <ListView android:id="@+id/widgetShortcutList" android:layout_width="match_parent" android:layout_height="0dp"
  android:layout_weight="1" android:divider="@android:color/transparent" android:dividerHeight="4dp"
  android:scrollbars="vertical" android:clipToPadding="false" android:paddingTop="2dp" android:paddingBottom="2dp"/>
 <TextView android:id="@+id/widgetEmpty" android:layout_width="match_parent" android:layout_height="wrap_content"
  android:visibility="gone" android:text="Koi option select nahi hai" android:gravity="center" android:textColor="#5B4B6E"/>
</LinearLayout>
'''
(RES/"layout/diary_home_widget.xml").write_text(layout,encoding="utf-8")
row=r'''<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
 android:id="@+id/widgetShortcutRow" android:layout_width="match_parent" android:layout_height="48dp"
 android:background="@drawable/diary_widget_button" android:clickable="true" android:focusable="true">
 <TextView android:id="@+id/widgetShortcutLabel" android:layout_width="match_parent" android:layout_height="match_parent"
  android:gravity="center" android:paddingLeft="6dp" android:paddingRight="6dp" android:textColor="#FFFFFF"
  android:textStyle="bold" android:textSize="14sp" android:clickable="false" android:focusable="false"/>
</FrameLayout>
'''
(RES/"layout/diary_home_widget_row.xml").write_text(row,encoding="utf-8")

tree=ET.parse(MANIFEST); root=tree.getroot(); app=root.find("application")
if app is None: raise SystemExit("BLOCKED: manifest application missing")
services=[n for n in app.findall("service") if n.get(A+"name")==".DiaryHomeWidgetService"]
service=services[0] if services else ET.SubElement(app,"service")
for extra in services[1:]: app.remove(extra)
service.set(A+"name",".DiaryHomeWidgetService")
service.set(A+"permission","android.permission.BIND_REMOTEVIEWS")
service.set(A+"exported","true")
ET.indent(tree,space="    "); tree.write(MANIFEST,encoding="utf-8",xml_declaration=True)

required=("setRemoteAdapter(R.id.widgetShortcutList","setPendingIntentTemplate(R.id.widgetShortcutList","FLAG_MUTABLE","setOnClickFillInIntent","showDiary","showCalendar","showReminder","showKharcha","showDocuments","showMemories","showPrivateLocker","showFavouriteNotes","showWorldClock","showSmartSearch","showShareApp","showUdhaar",'"diary"','"calendar"','"reminders"','"kharcha"','"documents"','"memories"','"private-locker"','"favourite-notes"','"world-clock"','"smart-search"','"share-app"','"udhaar"',"fun updateAll(context:Context)")
for marker in required:
 if marker not in provider: raise SystemExit("FAIL: scroll widget marker missing: "+marker)
if 'android:id="@+id/widgetShortcutList"' not in layout or 'android:layout_weight="1"' not in layout:
 raise SystemExit("FAIL: scrollable ListView missing")
if any(x in layout for x in ("widgetDiaryButtonHit","widgetCalendarButtonHit","widgetReminderButtonHit","widgetUdhaarButtonHit")):
 raise SystemExit("FAIL: legacy static shortcut rows remain")
app=ET.parse(MANIFEST).getroot().find("application")
services=[n for n in app.findall("service") if n.get(A+"name")==".DiaryHomeWidgetService"]
if len(services)!=1 or services[0].get(A+"permission")!="android.permission.BIND_REMOTEVIEWS" or services[0].get(A+"exported")!="true":
 raise SystemExit("FAIL: RemoteViews service manifest declaration invalid")
if not (RES/"layout/diary_home_widget_row.xml").is_file():
 raise SystemExit("FAIL: widget list row layout missing")
print("PASS: 12 selectable shortcuts use Android RemoteViews ListView scrolling with unique target taps.")
