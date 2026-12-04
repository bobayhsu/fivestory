# -*- coding: utf-8 -*-
"""AI0：拿掉「換順序」「套濾鏡」兩個子單元，簡化成 靶心人→心結人→二合一。
只對這個資料夾（ai0）裡的 index.html 動刀，ai/index.html 完全不受影響。
"""
from pathlib import Path

p = Path(__file__).with_name('index.html')
s = p.read_text(encoding='utf-8')

# ---------- 1) 兩段大區塊：用「起點錨點」+「終點錨點」切掉中間，不必整段搬文字 ----------

def cut_between(text, start_anchor, end_anchor, label):
    i = text.index(start_anchor)
    j = text.index(end_anchor, i)
    assert j > i, label
    return text[:i] + text[j:]

# 1a) 刪掉 <section id="ai-order"> 整段 + <section id="ai-filter"> 整段
#     (從 ai-order 開場標籤，一路切到 ai-compare 開場標籤之前)
ORDER_START = '<section class="slide ai v2" id="ai-order" data-transition="fade"'
COMPARE_START = '<section class="slide ai v2" id="ai-compare" data-transition="fade"'
s = cut_between(s, ORDER_START, COMPARE_START, 'ai-order/ai-filter section cut')

# 1b) TASKS 物件裡的 'ai-order' / 'ai-filter' 兩個條目
TASKS_START = "\n  'ai-order':{name:'換順序'"
TASKS_END = "\n };\n /* 2026-11-11 換順序、套濾鏡、心結人：選了練習故事，送出的提示詞也換成《故事名》 */"
s = cut_between(s, TASKS_START, TASKS_END, 'TASKS ai-order/ai-filter cut')

# ---------- 2) 逐條精準替換 ----------
pairs = [
  # 上方導覽列：拿掉「換順序」「套濾鏡」兩個分頁按鈕
  ['<div class="sd" data-go="ai-order">換順序</div><div class="sd" data-go="ai-filter">套濾鏡</div>',
   ''],

  # 總覽頁大標題：不再提「18 萬種變化」
  ['<h2 class="mH2">AI 加值：一個故事，18 萬種變化</h2>',
   '<h2 class="mH2">AI 加值：靶心人 × 心結人</h2>'],

  # 總覽卡片容器：加上 ai0Simple class，方便下面補一段簡化版排版 CSS
  ['<div class="meta mGrid five" id="metaTop">',
   '<div class="meta mGrid five ai0Simple" id="metaTop">'],

  # 拿掉「變多：5,040 × 36 = 181,440」整列
  ['<div class="mRowLab mRowTop"><span class="mRowTag">變多</span><span class="mRowText">一個故事，<em>18 萬種變化</em></span><span class="mPill">5,040 × 36 = 181,440</span></div>\n',
   ''],

  # 拿掉「換順序」「套濾鏡」兩張卡片，只留「靶心人」
  ['<div class="mCard g-bullseye" data-go="ai-bullseye"><p class="mName">靶心人</p><p class="mDesc">七步驟說故事</p></div><div class="mCard g-order" data-go="ai-order"><p class="mName">換順序</p><p class="mDesc">七步排列，5040 種講法</p></div><div class="mCard g-filter" data-go="ai-filter"><p class="mName">套濾鏡</p><p class="mDesc">36 種劇情模式</p></div>',
   '<div class="mCard g-bullseye" data-go="ai-bullseye"><p class="mName">靶心人</p><p class="mDesc">七步驟說故事</p></div>'],

  # 手機／直式閱讀版的標題，同步簡化
  ['<p class="rTitle">AI 加值｜<b>一個故事，18 萬種變化</b></p>',
   '<p class="rTitle">AI 加值｜<b>靶心人 × 心結人</b></p>'],

  # TASKS 的 forEach 清單：拿掉 ai-order / ai-filter
  ["['ai-order','ai-filter','ai-curve','ai-compare','ai-merge'].forEach(function(k){var f0=TASKS[k].p;",
   "['ai-curve','ai-compare','ai-merge'].forEach(function(k){var f0=TASKS[k].p;"],

  # 套濾鏡預設值已經沒有意義，清空
  ["var cur=null,opt={'ai-filter':'為愛情犧牲一切'}; /* 套濾鏡預設 22，和投影片一致 */",
   'var cur=null,opt={};'],

  # readerChips：拿掉 ai-order / ai-filter
  ["function readerChips(){['ai-bullseye','ai-order','ai-curve','ai-compare','ai-merge','ai-filter'].forEach(function(id){",
   "function readerChips(){['ai-bullseye','ai-curve','ai-compare','ai-merge'].forEach(function(id){"],

  # 手機掃碼「捲到指定單元」：ids 陣列與範圍（1 frame + 3 units → hash 2~4）
  ["var ids=['ai-frame','ai-bullseye','ai-order','ai-filter','ai-compare','ai-merge'],n=parseInt(location.hash.slice(1),10);\n if(n<2||n>6)return;",
   "var ids=['ai-frame','ai-bullseye','ai-compare','ai-merge'],n=parseInt(location.hash.slice(1),10);\n if(n<2||n>4)return;"],

  # 手機掃碼專用實作頁：ids / names 陣列與範圍
  ["var n=parseInt(location.hash.slice(1),10),ids=['ai-bullseye','ai-order','ai-filter','ai-compare','ai-merge'],names=['靶心人','換順序','套濾鏡','心結人','二合一'];\n if(n<2||n>6||!window.__aiRun)return;",
   "var n=parseInt(location.hash.slice(1),10),ids=['ai-bullseye','ai-compare','ai-merge'],names=['靶心人','心結人','二合一'];\n if(n<2||n>4||!window.__aiRun)return;"],

  # 手機／桌機配對同步：ids 陣列
  ["const ids=['ai-bullseye','ai-order','ai-filter','ai-compare','ai-merge'];",
   "const ids=['ai-bullseye','ai-compare','ai-merge'];"],

  # 配對 hash 格式：#2~token ... #6~token → #2~token ... #4~token
  ['/^#([2-6])~([A-Za-z0-9_-]{43})$/',
   '/^#([2-4])~([A-Za-z0-9_-]{43})$/'],

  # snapshot()：目前第幾個 unit 的合法範圍
  ['if(active<2||active>6||!input)return null;',
   'if(active<2||active>4||!input)return null;'],

  # apply()：收到遠端同步資料時，unit 合法範圍
  ["if(!s||!Number.isInteger(s.unit)||s.unit<2||s.unit>6||typeof s.story!=='string'||s.story.length>100000)return;",
   "if(!s||!Number.isInteger(s.unit)||s.unit<2||s.unit>4||typeof s.story!=='string'||s.story.length>100000)return;"],

  # apply()：換順序／套濾鏡 已經不存在，拿掉這兩個同步呼叫
  ["choose(s.order,'#ai-order .aiOrd');choose(s.plot,'#ai-filter .aiPlots .pl');\n   ",
   ''],

  # QR Code 彈窗：只留 3 個單元的連結，並指到 ai0 自己的路徑
  ['<div id="aiQrT" style="display:flex;gap:8px;justify-content:center;margin-bottom:16px;flex-wrap:wrap"><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai/#2" style="border:2px solid #C41F27;background:#C41F27;color:#fff;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">靶心人</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai/#3" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">換順序</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai/#4" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">套濾鏡</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai/#5" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">心結人</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai/#6" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">二合一</button></div>',
   '<div id="aiQrT" style="display:flex;gap:8px;justify-content:center;margin-bottom:16px;flex-wrap:wrap"><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai0/#2" style="border:2px solid #C41F27;background:#C41F27;color:#fff;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">靶心人</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai0/#3" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">心結人</button><button type="button" data-u="https://bobayhsu.github.io/fivestory/ai0/#4" style="border:2px solid #DDD6CC;background:#FBF9F6;color:#1E1C1A;font:800 15px inherit;padding:6px 14px;border-radius:999px;cursor:pointer">二合一</button></div>'],

  # 簡化版總覽排版：3 張卡片單排顯示（靶心人／心結人／二合一）
  ['<div id="stage">',
   '''<style id="ai0-simple-overrides">
#ai-frame>.meta.mGrid.five.ai0Simple{grid-template-columns:repeat(3,minmax(0,1fr))!important;grid-template-rows:84px 260px!important}
#ai-frame .mGrid.five.ai0Simple .mRowBot{grid-column:1/4!important;grid-row:1!important}
#ai-frame .mGrid.five.ai0Simple .g-bullseye{grid-column:1!important;grid-row:2!important;height:auto!important;align-items:center!important;justify-content:center!important}
#ai-frame .mGrid.five.ai0Simple .g-bullseye .mName{writing-mode:horizontal-tb!important;font-size:52px!important;letter-spacing:4px!important;margin:0 0 10px!important}
#ai-frame .mGrid.five.ai0Simple .g-xin{grid-column:2!important;grid-row:2!important}
#ai-frame .mGrid.five.ai0Simple .g-two{grid-column:3!important;grid-row:2!important}
</style>
<div id="stage">'''],
]

for a, b in pairs:
    assert a in s, 'MISSING: ' + a[:80]
    s = s.replace(a, b, 1)

p.write_text(s, encoding='utf-8')
print('ai0/index.html patched OK, new size =', len(s))
