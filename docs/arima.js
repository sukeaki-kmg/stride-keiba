(()=>{
const past={"クロワデュノール": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 5, "3-3-3-3", 18], ["2026.11.01", "東京", "天皇賞(秋 GI", "芝2000", 5, "6-6-6", 17], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 2, "5-5-4-3", 18], ["2026.05.03", "京都", "天皇賞(春 GI", "芝3200(外)", 1, "6-5-5-3", 15], ["2026.04.05", "阪神", "大阪杯 GI", "芝2000", 1, "8-8-6-4", 15]], "ダノンデサイル": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 3, "11-13-13-13", 18], ["2026.11.01", "東京", "天皇賞(秋 GI", "芝2000", 1, "14-16-16", 17], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 3, "11-12-12-9", 18], ["2026.04.05", "阪神", "大阪杯 GI", "芝2000", 3, "6-6-6-7", 15], ["2025.12.28", "中山", "有馬記念 GI", "芝2500", 3, "9-9-8-7", 16]], "エコロディノス": [["2026.10.04", "京都", "京都大賞典 GII", "芝2400(外)", 1, "2-2-2-2", 18], ["2026.06.28", "函館", "函館記念 GIII", "芝2000", 9, "4-4-4-2", 15], ["2026.04.05", "阪神", "大阪杯 GI", "芝2000", 15, "3-3-3-13", 15], ["2026.02.15", "京都", "京都記念 GII", "芝2200(外)", 3, "3-3-3-3", 12]], "アドマイヤテラ": [["2026.10.04", "パリロンシャン", "凱旋門賞 GI", "芝2400", 11, "", 16], ["2026.08.16", "札幌", "札幌記念 GII", "芝2000", 9, "8-6-2-2", 16], ["2026.05.03", "京都", "天皇賞(春 GI", "芝3200(外)", 3, "12-10-11-10", 15], ["2026.03.22", "阪神", "阪神大賞典 GII", "芝3000", 1, "6-6-5-3", 10], ["2025.12.28", "中山", "有馬記念 GI", "芝2500", 11, "4-4-4-4", 16]], "ファミリータイム": [["2026.11.08", "東京", "アルゼンチ GII", "芝2500", 1, "4-4-4-4", 18], ["2026.10.04", "京都", "京都大賞典 GII", "芝2400(外)", 12, "8-8-11-12", 18], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 6, "9-9-8-7", 18], ["2026.03.22", "阪神", "阪神大賞典 GII", "芝3000", 9, "2-2-2-8", 10], ["2026.01.18", "京都", "日経新春杯 GII", "芝2400(外)", 2, "1-1-1-1", 13]], "ヴェルテンベルク": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 14, "18-18-17-15", 18], ["2026.10.04", "京都", "京都大賞典 GII", "芝2400(外)", 7, "17-17-16-7", 18], ["2026.07.25", "アスコット", "キングジョ GI", "芝2390", 9, "", 9], ["2026.05.03", "京都", "天皇賞(春 GI", "芝3200(外)", 2, "15-15-15-12", 15], ["2026.02.21", "東京", "ダイヤモン GIII", "芝3400", 4, "11-12-13-12", 15]], "コスモキュランダ": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 15, "1-1-1-1", 18], ["2026.11.01", "東京", "天皇賞(秋 GI", "芝2000", 9, "3-3-3", 17], ["2026.09.20", "中山", "オールカマ GII", "芝2200(外)", 11, "6-6-6-10", 13], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 4, "1-1-1-1", 18], ["2026.03.28", "中山", "日経賞 GII", "芝2500", 7, "4-3-3-3", 15]], "メイショウタバル": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 11, "2-2-2-2", 18], ["2026.10.04", "パリロンシャン", "凱旋門賞 GI", "芝2400", 14, "", 16], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 1, "2-2-2-2", 18], ["2026.04.05", "阪神", "大阪杯 GI", "芝2000", 2, "1-1-1-1", 15], ["2025.12.28", "中山", "有馬記念 GI", "芝2500", 13, "2-2-1-1", 16]], "スティンガーグラス": [["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 13, "17-17-17-17", 18], ["2026.02.21", "東京", "ダイヤモン GIII", "芝3400", 1, "6-4-2-1", 15], ["2025.11.09", "東京", "アルゼンチ GII", "芝2500", 2, "14-9-9-8", 18], ["2025.07.27", "札幌", "札幌日経賞 L", "芝2600", 1, "6-7-8-8", 10]], "マスカレードボール": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 4, "6-6-6-5", 18], ["2026.11.01", "東京", "天皇賞(秋 GI", "芝2000", 11, "14-14-14", 17], ["2026.07.25", "アスコット", "キングジョ GI", "芝2390", 7, "", 9], ["2026.04.26", "シャティン", "QE2世C GI", "芝2000", 2, "7-8-8-8", 8], ["2025.11.30", "東京", "ジャパンC GI", "芝2400", 2, "10-8-9-9", 17]], "レガレイラ": [["2026.11.01", "東京", "天皇賞(秋 GI", "芝2000", 3, "10-9-10", 17], ["2026.09.20", "中山", "オールカマ GII", "芝2200(外)", 4, "3-5-3-3", 13], ["2026.06.14", "阪神", "宝塚記念 GI", "芝2200", 7, "11-12-10-9", 18], ["2025.12.28", "中山", "有馬記念 GI", "芝2500", 4, "14-14-15-12", 16], ["2025.11.16", "京都", "エリザベス GI", "芝2200(外)", 1, "9-10-10-8", 16]], "ヘデントール": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 8, "13-12-11-11", 18], ["2026.10.04", "京都", "京都大賞典 GII", "芝2400(外)", 5, "14-14-15-17", 18], ["2026.05.03", "京都", "天皇賞(春 GI", "芝3200(外)", 5, "9-9-9-8", 15], ["2026.02.15", "京都", "京都記念 GII", "芝2200(外)", 8, "11-11-11-11", 12], ["2025.05.04", "京都", "天皇賞(春 GI", "芝3200(外)", 1, "6-7-6-5", 15]], "ロブチェン": [["2026.10.25", "京都", "菊花賞 GI", "芝3000(外)", 14, "12-12-8-5", 18], ["2026.09.21", "阪神", "神戸新聞杯 GII", "芝2400(外)", 1, "5-7-8-4", 11], ["2026.05.31", "東京", "東京優駿 GI", "芝2400", 1, "9-10-9-8", 18], ["2026.04.19", "中山", "皐月賞 GI", "芝2000", 1, "1-1-1-1", 18], ["2026.02.15", "東京", "共同通信杯 GIII", "芝1800", 3, "4-4-4", 9]], "ジュウリョクピエロ": [["2026.11.15", "京都", "エリザベス GI", "芝2200(外)", 11, "16-16-16-16", 18], ["2026.05.24", "東京", "優駿牝馬 GI", "芝2400", 1, "13-12-14-14", 18], ["2026.04.12", "阪神", "忘れな草賞 L", "芝2000", 1, "14-14-13-9", 14], ["2026.01.04", "京都", "3歳1勝クラス", "芝2000", 1, "4-4-4-4", 7]], "バステール": [["2026.10.25", "京都", "菊花賞 GI", "芝3000(外)", 2, "16-16-16-12", 18], ["2026.09.13", "中山", "セントライ GII", "芝2200(外)", 13, "15-15-14-15", 16], ["2026.05.31", "東京", "東京優駿 GI", "芝2400", 3, "18-18-2-2", 18], ["2026.04.19", "中山", "皐月賞 GI", "芝2000", 11, "18-18-18-17", 18], ["2026.03.08", "中山", "ディープ記 GII", "芝2000", 1, "9-9-8-8", 10]], "ゴリアット": [["2026.11.29", "東京", "ジャパンC GI", "芝2400", 6, "9-9-9-9", 18], ["2026.09.27", "ケルン", "オイロパ賞 GI", "芝2400", 1, "", 7], ["2026.07.25", "アスコット", "キングジョ GI", "芝2390", 5, "", 9], ["2026.06.20", "アスコット", "ハードウィ GII", "芝2390", 3, "11-11-11-6", 12], ["2026.05.31", "シャンティイ", "シャンティ GII", "芝2400", 1, "5-5-4-3", 6]]}
const code='202612270611', r=races.find(x=>x.code===code)
if(!r?.ready)return
const link=$('grand')
link.hidden=false
if(!special)return
link.href='?race='+code
link.textContent='← 週末の全レースに戻る'
document.title='有馬記念 2026 ｜ STRIDE'
document.body.classList.add('gp')
const panel=document.createElement('section')
panel.id='arima'
document.querySelector('main nav').before(panel)
const make=(parent,tag,text,cls)=>{
  const e=document.createElement(tag)
  if(text!=null)e.textContent=text
  if(cls)e.className=cls
  parent.append(e)
  return e
}
const jump=make(panel,'div',null,'jump')
for(const [label,id] of [['展開予想','pace'],['全頭・オッズ','market'],['券種別の買い目','ticketSlot']])
  make(jump,'a',label+' ↓').href='#'+id
const sum=xs=>xs.reduce((a,b)=>a+b,0)
const pct=x=>Math.round(x*100)+'%'
const win=arimaOdds[1],place=arimaOdds[2]
const runners=r.field.filter(x=>!x[8]).map(([num,frame,name,p,form,index,rider,rec],i)=>{
  const runs=past[name]||[]
  const long=runs.filter(x=>/^芝/.test(x[3]) && parseInt(x[3].slice(1))>=2400)
  const local=runs.filter(x=>x[1]==='中山')
  const grades=runs.filter(x=>/ GI$/.test(x[2]))
  const rate=xs=>(xs.filter(x=>x[4]<=3).length+1)/(xs.length+2)
  const points=runs.filter(x=>x[5]&&x[6]>1).map(x=>(Number(x[5].split('-')[0])-1)/(x[6]-1))
  const pos=points.length?sum(points)/points.length:0.5
  const style=!points.length?'不明':pos<.33?'前方':pos>.66?'後方':'中団'
  const jockey=rec?(sum(rec.slice(1,4))+6)/(sum(rec.slice(1))+20):.3
  const base=.30*index+25*rate(long)+20*rate(grades)+15*rate(local)+10*jockey
  return {num,frame,name,index,rider,runs,long,local,grades,pos,style,base,rank:i+1,od:win?.rows[num],pl:place?.rows[num]}
})
if(runners.length<3)return
const stat=xs=>xs.length?xs.filter(x=>x[4]<=3).length+'/'+xs.length:'未経験※'
const label=x=>x.num+' '+x.name
make(panel,'h2','01　展開別の予想').id='pace'
const front=runners.filter(x=>x.style==='前方').sort((a,b)=>a.pos-b.pos)
make(panel,'p','先行候補　'+(front.map(label).join(' ／ ')||'該当なし')+'。過去の最初の通過順を頭数で補正し、平均位置で分類。')
const controls=make(panel,'div',null,'modes'),story=make(panel,'div')
const modes=['前残り','標準','差し優勢']
function simulate(m){
  Array.from(controls.children).forEach((b,i)=>b.setAttribute('aria-pressed',i===m))
  story.replaceChildren()
  const order=runners.map(x=>({...x,value:x.base+(m-1)*(x.pos-.5)*16})).sort((a,b)=>b.value-a.value||a.num-b.num)
  const [a,b,c]=order
  make(story,'p',['先行勢が競らず、前で運んだ馬が余力を残す想定。','位置取りの加点なし。近走に加え、長距離・GⅠ・中山での安定感を評価。','先行争いが長引き、後方待機組の追い込みが届く想定。'][m])
  const picks=make(story,'div',null,'podium')
  order.slice(0,3).forEach((x,i)=>{
    const card=make(picks,'div')
    make(card,'small',['◎ 本命','○ 対抗','▲ 単穴'][i]+'　'+x.value.toFixed(1)+' pt')
    make(card,'b',label(x))
    make(card,'span',x.style+' ／ 通常'+x.rank+'位')
  })
  make(story,'p',a.name+'は芝2400m以上で'+stat(a.long)+'、GⅠで'+stat(a.grades)+'が3着以内。'+
    (a.runs.some(x=>x[4]>=10)?'近走に二桁着順もあり、着順の振れ幅に注意。':'直近の対象走では二桁着順なし。'))
  for(const x of [b,c]){
    const last=x.runs[0]
    if(last)make(story,'p',x.name+'は前走の'+last[2]+'で'+last[4]+'着。対象'+x.runs.length+'走で'+x.runs.filter(y=>y[4]===1).length+'勝。'+
      (x.long.length?'芝2400m以上は'+x.long.length+'走中'+x.long.filter(y=>y[4]<=3).length+'回が3着以内。':'対象走に芝2400m以上がなく距離評価は保留。'))
  }
  const gaps=order.filter(x=>x.od&&x.od[2]>=6&&x.od[2]>order.indexOf(x)+1).slice(0,2)
  if(gaps.length)make(story,'p','人気より高く評価した穴候補　'+gaps.map(x=>label(x)+'（単勝'+x.od[2]+'人気 → 特設'+(order.indexOf(x)+1)+'位）').join(' ／ ')+'。人気差は割安さを保証しません。')
  make(story,'b','比較用の組み合わせ　馬連 '+a.num+'−'+b.num+'　／　3連複 '+[a,b,c].map(x=>x.num).sort((a,b)=>a-b).join('−'))
  make(story,'p','相手候補　'+order.slice(3,6).map(label).join(' ／ '))
}
modes.forEach((mode,i)=>make(controls,'button',mode).onclick=()=>simulate(i))
simulate(1)
const method=make(panel,'details')
make(method,'summary','特設指数の算出方法と本予想の違い')
make(method,'p','通常の近走指数30%＋芝2400m以上25%＋GⅠ20%＋中山15%＋騎手10%。馬の各条件は（3着以内数＋1）÷（対象走数＋2）、騎手は（年内3着以内数＋6）÷（騎乗数＋20）で補正。通過位置を先頭0、最後尾1に換算し、展開に応じて平均位置と0.5の差×16点を加減。記録なしは位置補正なし。条件は重複あり。勝率を示す値ではありません。')
make(panel,'p','展開別は参考試算です。確定・的中集計の対象は通常版の本予想と券種別の買い目です。')
make(panel,'h2','02　全頭分析とオッズ').id='market'
const status=x=>!x?'配信待ち':(x.status==='yoso'?'予想オッズ（発売値ではありません）':x.status==='result'?'確定オッズ':'配信オッズ')+'　'+x.time.slice(5,16)
make(panel,'p','単勝　'+status(win)+'　／　複勝　'+status(place)+'（日本時間）')
const source=make(panel,'a','netkeiba で最新オッズを確認 ↗')
source.href='https://race.netkeiba.com/odds/index.html?race_id=202606050811'
make(panel,'p','馬名をタップして過去5走を表示。通常順位と単勝人気を比較できます。※過去5走欄のうち着順を取得できたレースのみ。未経験はこの範囲内。')
const sorting=make(panel,'select')
sorting.setAttribute('aria-label','分析の並び順')
;['通常予想順','単勝人気順','馬番順','特設指数順（標準）'].forEach((v,i)=>sorting.add(new Option(v,i)))
const list=make(panel,'div',null,'arlist')
function display(){
  list.replaceChildren()
  const key=[x=>x.rank,x=>x.od?.[2]||99,x=>x.num,x=>-x.base][sorting.selectedIndex]
  for(const x of [...runners].sort((a,b)=>key(a)-key(b))){
    const d=make(list,'details'),h=make(d,'summary')
    make(h,'small','通常 '+x.rank+'位')
    const name=make(h,'div')
    make(name,'b',label(x))
    make(name,'small',x.frame+'枠　'+x.rider+'　'+x.style)
    make(h,'span',x.od?'単 '+x.od[0].toFixed(1)+'倍　'+x.od[2]+'人気':'単 —')
    make(h,'span',x.pl?'複 '+x.pl.slice(0,2).map(n=>n.toFixed(1)).join('〜')+'倍':'複 —')
    make(h,'i','＋')
    const gap=x.od?.[2]-x.rank
    make(d,'p','特設 '+x.base.toFixed(1)+' pt　／　近走 '+x.index+(x.od?'　／　'+(gap?'通常評価は人気より'+Math.abs(gap)+'つ'+(gap>0?'上':'下'):'通常評価と人気が一致'):''))
    make(d,'p','3着以内　芝2400m以上 '+stat(x.long)+'　｜　中山 '+stat(x.local)+'　｜　GⅠ '+stat(x.grades))
    for(const [date,venue,title,dist,finish,pos] of x.runs)
      make(d,'div',finish+'着　'+date+'　'+venue+' '+title+'　'+dist+'　通過 '+(pos||'—'),'past')
  }
}
sorting.onchange=display
display()
make(panel,'h2','03　通常版の本予想・騎手・買い目')
})()
