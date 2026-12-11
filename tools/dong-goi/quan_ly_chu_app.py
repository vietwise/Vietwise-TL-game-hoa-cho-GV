"""Khu Quản lý của chủ app, gắn ẩn vào app Trợ lý Game-học (index.html ở gốc repo).

Chị Hồng chốt 11/12/2026: gộp app "Quản lý Game-học" (quan-ly/) vào app Thầy Cô, chỉ chị thấy,
app vẫn miễn phí vĩnh viễn cho Thầy Cô (không mã kích hoạt, không thu phí).

Cách mở (không có nút nào hiện cho Thầy Cô):
- Chạm 5 lần liền vào logo cuốn sách ở đầu app, hoặc mở địa chỉ app có đuôi #quan-ly.
- Gõ mã quản lý (thuộc tính MA_QUAN_LY của Apps Script Sổ Thầy Cô). Mã được Apps Script kiểm
  trên máy chủ Google; sai mã thì không có dữ liệu nào về máy. Trang app không chứa dữ liệu Thầy Cô.
- Ô "Nhớ máy này" đánh dấu sẵn (chị chốt 11/12/2026: "chị là chủ nên mở app phiên bản chủ, không cần
  nhập mã"). Gõ mã một lần trên mỗi máy của chị; từ đó mở app là vào thẳng bản chủ app, không hỏi mã.
  Bấm "Về app" để xem bản Thầy Cô; nút nhỏ "Quản lý" ở đầu app để vào lại. "Khoá lại" xoá mã trên máy.

dung_trang_dau.py chèn QL_CSS vào <style>, QL_HTML và QL_JS trước </body>.
"""

QL_CSS = """
/* ===== Quản lý của chủ app (ẩn, chỉ chị Hồng mở được bằng mã quản lý) ===== */
#ql-nut{display:inline-flex;align-items:center;gap:6px;margin-top:8px;border:1.5px solid var(--vang);background:#FEF6D9;color:var(--blue);border-radius:999px;padding:4px 12px;font:600 13px/1.4 inherit;cursor:pointer}
#ql-nut[hidden]{display:none!important}
#ql-khoa{border:0;border-radius:16px;padding:0;max-width:420px;width:calc(100% - 32px);color:var(--ink)}
#ql-khoa::backdrop,#ql-hop::backdrop{background:rgba(20,25,50,.5)}
#ql-khoa form{padding:20px}
#ql-khoa h2{margin:0 0 6px;font-size:19px;color:var(--blue)}
#ql-khoa p{margin:0 0 12px;color:var(--mut);font-size:14.5px}
#ql-khoa input[type=password]{width:100%;font:inherit;padding:10px 12px;border:1.5px solid var(--line);border-radius:10px}
#ql-khoa .nho-may{display:flex;gap:8px;align-items:center;margin:12px 0 0;font-size:14.5px}
#ql-khoa .loi{color:#B42318;font-size:14px;min-height:20px;margin:8px 0 0}
#ql-khoa .hang,#ql .hang,#ql-hop .hang{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;margin-top:12px}
#ql .nut,#ql-khoa .nut,#ql-hop .nut{font:600 14.5px/1.3 inherit;border-radius:999px;padding:10px 18px;min-height:44px;cursor:pointer;border:2px solid var(--blue);background:#fff;color:var(--blue);text-decoration:none;display:inline-flex;align-items:center}
#ql .nut.chinh,#ql-khoa .nut.chinh,#ql-hop .nut.chinh{background:var(--vang);border-color:var(--vang);color:var(--blue)}
#ql .nut:disabled,#ql-khoa .nut:disabled,#ql-hop .nut:disabled{opacity:.55;cursor:default}
#ql{position:fixed;inset:0;z-index:9998;background:var(--kem);color:var(--ink);overflow:auto;-webkit-overflow-scrolling:touch}
#ql[hidden]{display:none!important}
#ql .dau{position:sticky;top:0;z-index:2;background:var(--blue);color:#fff;padding:10px 16px;padding-top:calc(10px + env(safe-area-inset-top,0px));display:flex;align-items:center;gap:10px;flex-wrap:wrap}
#ql .dau h2{margin:0;font-size:18px;flex:1;min-width:180px;color:#fff}
#ql .dau small{display:block;font-weight:400;opacity:.85;font-size:12.5px}
#ql .dau .nut{background:#fff;border-color:#fff;padding:6px 14px;min-height:38px}
#ql .dau .nut.chinh{background:var(--vang);border-color:var(--vang)}
#ql .the-ql{display:flex;gap:4px;padding:0 16px;background:#fff;border-bottom:1px solid var(--line);overflow-x:auto}
#ql .the-ql button{border:0;background:none;padding:12px 14px;font:inherit;color:var(--mut);cursor:pointer;border-bottom:3px solid transparent;white-space:nowrap}
#ql .the-ql button[aria-selected=true]{color:var(--blue);border-bottom-color:var(--cam);font-weight:600}
#ql .than{max-width:1200px;margin:0 auto;padding:16px 16px 40px}
#ql .ql-p{display:none}#ql .ql-p.on{display:block}
#ql .luoi{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}
#ql .o{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;border-top:4px solid var(--vang)}
#ql .o b{display:block;font-size:28px;line-height:1.15;font-weight:600}
#ql .o span{color:var(--mut);font-size:13px}
#ql .o.c1 b{color:var(--blue)}#ql .o.c2 b{color:var(--xanh)}#ql .o.c3 b{color:var(--cam)}#ql .o.c4 b{color:var(--xam)}
#ql h3{font-size:16px;margin:20px 0 8px;color:var(--blue)}
#ql .hai{display:grid;grid-template-columns:1fr 1fr;gap:12px}
@media(max-width:760px){#ql .hai{grid-template-columns:1fr}}
#ql .khung{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px}
#ql .thanh{display:grid;grid-template-columns:minmax(90px,140px) 1fr 32px;align-items:center;gap:8px;margin:5px 0;font-size:14px}
#ql .thanh i{display:block;height:12px;border-radius:6px;background:var(--blue)}
#ql .thanh.mon i{background:var(--xanh)}
#ql .loc{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
#ql .loc input,#ql .loc select,#ql-hop select,#ql-hop textarea{font:inherit;padding:8px 10px;border:1.5px solid var(--line);border-radius:10px;background:#fff;color:var(--ink)}
#ql .loc input,#ql .loc select{width:auto;margin:0}
#ql .loc input{flex:1 1 220px;min-width:180px}
@media(max-width:620px){#ql .loc select{flex:1 1 45%}}
#ql .bang{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:14px}
#ql table{border-collapse:collapse;width:100%;font-size:14px}
#ql th,#ql td{padding:9px 10px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
#ql th{background:#F1F3EC;cursor:pointer;white-space:nowrap;font-weight:600}
#ql tbody tr{cursor:pointer}#ql tbody tr:hover{background:#FEF6D9}
#ql .tag{display:inline-block;padding:1px 8px;border-radius:10px;font-size:12px;font-weight:600;white-space:nowrap;background:#E8ECFF;color:var(--blue)}
#ql .tag.moi{background:#FFEFE5;color:#A33E0A}#ql .tag.tot{background:#EAF5E2;color:#2E6B10}#ql .tag.ho{background:#FEF6D9;color:#7A5A00}#ql .tag.dung{background:#EEE;color:#555}
#ql .gan{color:var(--xanh)}#ql .lau{color:#A33E0A}#ql .chua{color:var(--xam)}
#ql .mo-ta{color:var(--mut);font-size:13px}
#ql .bao{padding:10px 14px;border-radius:12px;margin-bottom:12px;background:#FEF6D9;border:1px solid var(--vang)}
#ql .bao.loi{background:#FDECEC;border-color:#E3A0A0}
#ql .rieng{margin-top:18px;font-size:13px;color:var(--mut)}
#ql-hop{border:0;border-radius:16px;padding:0;max-width:520px;width:calc(100% - 32px);color:var(--ink)}
#ql-hop .trong{padding:18px 20px}
#ql-hop h3{margin:0 0 4px;color:var(--blue)}
#ql-hop dl{display:grid;grid-template-columns:120px 1fr;gap:4px 10px;margin:12px 0;font-size:14px}
#ql-hop dt{color:var(--mut)}#ql-hop dd{margin:0;overflow-wrap:anywhere}
#ql-hop label{display:block;margin:10px 0 4px;font-weight:600;font-size:14px}
#ql-hop textarea,#ql-hop select{width:100%}
"""

QL_HTML = """
<!-- ===== QUẢN LÝ CỦA CHỦ APP (ẩn với Thầy Cô; mở bằng mã quản lý, Apps Script kiểm mã) ===== -->
<dialog id="ql-khoa" aria-labelledby="ql-khoa-t"><form id="ql-khoa-f" novalidate>
  <h2 id="ql-khoa-t">Quản lý của chủ app</h2>
  <p>Phần này chỉ dành cho người quản lý Vườn Game-học. Thầy Cô bấm Đóng để quay lại app.</p>
  <label for="ql-ma" style="display:block;font-weight:600;margin-bottom:4px">Mã quản lý</label>
  <input type="password" id="ql-ma" autocomplete="current-password" maxlength="200">
  <label class="nho-may"><input type="checkbox" id="ql-nho" checked> Nhớ máy này: từ nay mở app là vào thẳng bản của chủ app, không hỏi mã (máy mượn thì bỏ dấu)</label>
  <p class="loi" id="ql-khoa-loi" aria-live="polite"></p>
  <div class="hang"><button type="button" class="nut" id="ql-khoa-dong">Đóng</button><button type="submit" class="nut chinh" id="ql-khoa-mo">Mở</button></div>
</form></dialog>

<div id="ql" hidden role="dialog" aria-modal="true" aria-labelledby="ql-t">
  <div class="dau">
    <h2 id="ql-t">Quản lý Game-học<small id="ql-luc">Sổ Thầy Cô · chỉ người quản lý thấy</small></h2>
    <button type="button" class="nut chinh" id="ql-tai">Tải lại</button>
    <button type="button" class="nut" id="ql-xoa">Khoá lại</button>
    <button type="button" class="nut" id="ql-dong" aria-label="Đóng quản lý, về app">✕ Về app</button>
  </div>
  <div class="the-ql" role="tablist">
    <button type="button" role="tab" data-ql="tong" aria-selected="true">Tổng quan</button>
    <button type="button" role="tab" data-ql="ds" aria-selected="false">Thầy Cô</button>
  </div>
  <div class="than">
    <div class="bao" id="ql-bao" hidden></div>
    <section class="ql-p on" id="ql-p-tong">
      <div class="luoi">
        <div class="o c1"><b id="ql-s-dk">0</b><span>Thầy Cô đã đăng ký</span></div>
        <div class="o c3"><b id="ql-s-moi">0</b><span>Đăng ký mới 7 ngày qua</span></div>
        <div class="o c2"><b id="ql-s-dung">0</b><span>Máy mở app trong 7 ngày qua</span></div>
        <div class="o c4"><b id="ql-s-lau">0</b><span>Lâu không mở (trên 30 ngày)</span></div>
        <div class="o c1"><b id="ql-s-game">0</b><span>Game đã lưu trong app</span></div>
        <div class="o c4"><b id="ql-s-an">0</b><span>Máy dùng app chưa đăng ký</span></div>
      </div>
      <div class="hai">
        <div><h3>Theo tỉnh, thành</h3><div class="khung" id="ql-b-tinh"></div></div>
        <div><h3>Theo môn dạy</h3><div class="khung" id="ql-b-mon"></div></div>
      </div>
      <h3>Cần chị để ý</h3>
      <div class="khung" id="ql-de-y"></div>
    </section>
    <section class="ql-p" id="ql-p-ds">
      <div class="loc">
        <input type="search" id="ql-tim" placeholder="Tìm tên, trường, liên hệ, ghi chú…" aria-label="Tìm Thầy Cô">
        <select id="ql-l-tinh" aria-label="Lọc theo tỉnh"><option value="">Mọi tỉnh</option></select>
        <select id="ql-l-mon" aria-label="Lọc theo môn"><option value="">Mọi môn</option></select>
        <select id="ql-l-tt" aria-label="Lọc theo trạng thái"><option value="">Mọi trạng thái</option></select>
        <select id="ql-l-dung" aria-label="Lọc theo mức dùng"><option value="">Mọi mức dùng</option><option value="7">Mở trong 7 ngày</option><option value="30">Lâu không mở</option><option value="0">Chưa mở lần nào</option></select>
        <button type="button" class="nut" id="ql-csv">Xuất Excel (CSV)</button>
      </div>
      <p class="mo-ta" id="ql-dem"></p>
      <div class="bang"><table>
        <thead><tr>
          <th data-k="ho_ten">Họ tên</th><th data-k="truong">Trường</th><th data-k="tinh">Tỉnh</th><th data-k="mon">Môn</th>
          <th data-k="ngay_dang_ky">Đăng ký</th><th data-k="lan_cuoi">Mở gần nhất</th><th data-k="so_ngay_dung">Ngày dùng</th><th data-k="so_game_luu">Game lưu</th><th data-k="trang_thai">Trạng thái</th>
        </tr></thead>
        <tbody id="ql-ds"></tbody>
      </table></div>
    </section>
    <p class="rieng">Dữ liệu Thầy Cô nằm trong Google Sheet "Sổ Thầy Cô Game-học" của Vietwise. Trang app không chứa dữ liệu này; chỉ khi đúng mã quản lý, Apps Script mới gửi danh sách về máy. App vẫn miễn phí vĩnh viễn cho Thầy Cô.</p>
  </div>
</div>

<dialog id="ql-hop"><div class="trong">
  <h3 id="ql-h-ten"></h3><div class="mo-ta" id="ql-h-truong" style="color:var(--mut);font-size:13px"></div>
  <dl id="ql-h-tt"></dl>
  <div id="ql-h-lh" class="hang" style="justify-content:flex-start"></div>
  <label for="ql-h-trang">Trạng thái</label>
  <select id="ql-h-trang"></select>
  <label for="ql-h-ghi">Ghi chú của chị</label>
  <textarea id="ql-h-ghi" rows="3" maxlength="500"></textarea>
  <div id="ql-h-bao" style="color:var(--mut);font-size:13px;margin-top:6px"></div>
  <div class="hang"><button type="button" class="nut" id="ql-h-dong">Đóng</button><button type="button" class="nut chinh" id="ql-h-luu">Lưu</button></div>
</div></dialog>
"""

QL_JS = r"""
<script>
/* Quản lý của chủ app: ẩn với Thầy Cô. Mở bằng chạm 5 lần vào logo hoặc đuôi #quan-ly.
   Mã quản lý do Apps Script kiểm trên máy chủ; trang không chứa dữ liệu Thầy Cô. */
(function(){
'use strict';
var $=function(id){return document.getElementById(id)};
var NGUON='https://vietwise.github.io/Vietwise-TL-game-hoa-cho-GV/phien-ban.json';
var MAU_URL=/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/;
// Dùng lại khoá của app quan-ly/ cũ (cùng địa chỉ vietwise.github.io) để máy chị đã nhớ mã thì mở thẳng.
var K={ma:'qlgh-ma',dl:'qlgh-dulieu',url:'qlgh-url'};
var TT=['Mới','Đã liên hệ','Đang dùng tốt','Cần hỗ trợ','Tạm dừng'];
var LOP_TT={'Mới':'moi','Đang dùng tốt':'tot','Cần hỗ trợ':'ho','Tạm dừng':'dung'};
function doc(k){try{return localStorage.getItem(k)||''}catch(e){return''}}
function ghi(k,v){try{v==null?localStorage.removeItem(k):localStorage.setItem(k,v)}catch(e){}}
var url='',ma='',D={dang_ky:[],su_dung:[],luc:''},ds=[],sapK='ngay_dang_ky',sapNguoc=true,dangMo=null,saiLan=0,nghiDen=0;

function layUrl(){
  if(url)return Promise.resolve(url);
  return fetch(NGUON,{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){
    var u=j&&j.so_thay_co;if(u&&MAU_URL.test(u)){url=u;return u}throw 0})
    .catch(function(){var u=doc(K.url);if(u&&MAU_URL.test(u)){url=u;return u}throw new Error('url')});
}
function taiDs(m){return layUrl().then(function(u){
  return fetch(u+'?viec=danh_sach&ma='+encodeURIComponent(m),{cache:'no-store'}).then(function(r){return r.json()})})}

// ---- cửa vào ẩn ----
function moKhoa(){
  var m=doc(K.ma);
  if(m){ma=m;moQl();return}
  $('ql-ma').value='';$('ql-nho').checked=true;$('ql-khoa-loi').textContent='';
  try{$('ql-khoa').showModal()}catch(e){$('ql-khoa').setAttribute('open','')}
  setTimeout(function(){$('ql-ma').focus()},50);
}
$('ql-khoa-dong').addEventListener('click',function(){$('ql-khoa').close()});
$('ql-khoa-f').addEventListener('submit',function(e){e.preventDefault();
  var m=$('ql-ma').value,loi=$('ql-khoa-loi'),b=$('ql-khoa-mo');
  if(Date.now()<nghiDen){loi.textContent='Chờ một chút rồi thử lại nhé.';return}
  if(m.length<12){loi.textContent='Mã chưa đúng.';return}
  b.disabled=true;loi.textContent='Đang kiểm mã…';
  taiDs(m).then(function(j){b.disabled=false;
    if(!j||!j.ok){saiLan++;if(saiLan>=3)nghiDen=Date.now()+saiLan*10000;loi.textContent='Mã chưa đúng.';return}
    saiLan=0;ma=m;
    if($('ql-nho').checked){ghi(K.ma,m)}
    nhan(j);$('ql-khoa').close();hienQl();nutDau();
  }).catch(function(){b.disabled=false;loi.textContent='Chưa kết nối được Sổ Thầy Cô. Kiểm tra mạng rồi thử lại.'});
});

var cham=0,chamLuc=0;
function ganLogo(){var l=document.querySelector('.hero-logo');if(!l)return;
  l.addEventListener('click',function(){var t=Date.now();if(t-chamLuc>1500)cham=0;chamLuc=t;if(++cham>=5){cham=0;moKhoa()}});}
function nutDau(){
  var n=$('ql-nut');
  if(!n&&!doc(K.ma))return;
  if(!n){var noi=document.querySelector('header .hero-row > div');if(!noi)return;
    n=document.createElement('button');n.type='button';n.id='ql-nut';n.textContent='Quản lý';n.title='Quản lý của chủ app';
    n.addEventListener('click',moKhoa);noi.appendChild(n)}
  n.hidden=!doc(K.ma);
}
function theoDuoi(){if(location.hash==='#quan-ly'){try{history.replaceState(null,'',location.pathname+location.search)}catch(e){}moKhoa()}}
window.addEventListener('hashchange',theoDuoi);

// ---- mở, đóng ----
function hienQl(){$('ql').hidden=false;document.body.style.overflow='hidden';veTat()}
function moQl(){
  try{var cu=JSON.parse(doc(K.dl)||'null');if(cu&&cu.dang_ky)D=cu}catch(e){}
  hienQl();taiLai();
}
$('ql-dong').addEventListener('click',function(){$('ql').hidden=true;document.body.style.overflow='';try{sessionStorage.setItem('ql-ve-app','1')}catch(e){}});
$('ql-xoa').addEventListener('click',function(){
  ghi(K.ma,null);ghi(K.dl,null);ma='';D={dang_ky:[],su_dung:[],luc:''};ds=[];
  $('ql').hidden=true;document.body.style.overflow='';nutDau();
});
$('ql-tai').addEventListener('click',taiLai);
function bao(t,loi){var b=$('ql-bao');b.hidden=!t;b.textContent=t||'';b.className='bao'+(loi?' loi':'')}
function nhan(j){D={dang_ky:j.dang_ky||[],su_dung:j.su_dung||[],luc:j.luc||new Date().toISOString()};if(doc(K.ma))ghi(K.dl,JSON.stringify(D));bao('')}
function taiLai(){
  if(!ma){moKhoa();return}
  bao('Đang tải danh sách…');
  taiDs(ma).then(function(j){
    if(!j||!j.ok){ghi(K.ma,null);ghi(K.dl,null);ma='';nutDau();bao('Sổ Thầy Cô không nhận mã đã nhớ (có thể chị vừa đổi mã). Bấm Khoá lại rồi mở lại bằng mã mới.',true);return}
    nhan(j);veTat()})
  .catch(function(){bao('Không tải được (mất mạng). Đang hiện bản lưu gần nhất trên máy.',true)});
}

// ---- ngày ----
function ngay(s){if(!s)return null;var m=String(s).match(/(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2}))?/);if(m)return new Date(+m[1],m[2]-1,+m[3],+(m[4]||0),+(m[5]||0));
  m=String(s).match(/(\d{1,2})\/(\d{1,2})\/(\d{4})(?:\s+(\d{1,2}):(\d{2}))?/);if(m)return new Date(+m[3],m[2]-1,+m[1],+(m[4]||0),+(m[5]||0));return null}
function soNgay(s){var d=ngay(s);return d?Math.max(0,Math.floor((Date.now()-d)/864e5)):null}
function vn(s){var d=ngay(s);if(!d)return'';return('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+d.getFullYear()}
function el(tag,cls,txt){var x=document.createElement(tag);if(cls)x.className=cls;if(txt!=null)x.textContent=txt;return x}
function cacMon(s){return String(s||'').split(/[,;]/).map(function(x){return x.trim()}).filter(Boolean)}

// ---- gộp đăng ký với sử dụng ----
function gop(){
  var sd={};(D.su_dung||[]).forEach(function(r){sd[r.ma_may]=r});
  ds=(D.dang_ky||[]).map(function(r){var u=sd[r.ma_may]||{};return{
    ma_may:r.ma_may,ho_ten:r.ho_ten||'',truong:r.truong||'',tinh:r.tinh||'',mon:r.mon||'',cap:r.cap||'',lien_he:r.lien_he||'',
    ngay_dang_ky:r.ngay_dang_ky||'',trang_thai:r.trang_thai||'Mới',ghi_chu:r.ghi_chu||'',
    lan_dau:u.lan_dau||'',lan_cuoi:u.lan_cuoi||'',so_lan_mo:+u.so_lan_mo||0,so_ngay_dung:+u.so_ngay_dung||0,so_game_luu:+u.so_game_luu||0,phien_ban:u.phien_ban||'',thiet_bi:u.thiet_bi||''}});
  var co={};ds.forEach(function(r){co[r.ma_may]=1});
  return (D.su_dung||[]).filter(function(r){return!co[r.ma_may]});
}
function veThanh(id,dem,cls){var b=$(id);b.textContent='';var arr=Object.keys(dem).map(function(k){return[k,dem[k]]}).sort(function(a,b){return b[1]-a[1]}).slice(0,10);
  if(!arr.length){b.appendChild(el('div','mo-ta','Chưa có dữ liệu'));return}
  var max=arr[0][1];arr.forEach(function(a){var h=el('div','thanh'+(cls?' '+cls:''));h.appendChild(el('span','',a[0]));var w=el('span');var i=el('i');i.style.width=Math.max(4,a[1]/max*100)+'%';w.appendChild(i);h.appendChild(w);h.appendChild(el('b','',a[1]));b.appendChild(h)})}
function veTong(){
  var an=gop(),tatCa=D.su_dung||[];
  $('ql-s-dk').textContent=ds.length;
  $('ql-s-moi').textContent=ds.filter(function(r){var n=soNgay(r.ngay_dang_ky);return n!=null&&n<7}).length;
  $('ql-s-dung').textContent=tatCa.filter(function(r){var n=soNgay(r.lan_cuoi);return n!=null&&n<7}).length;
  var lau=ds.filter(function(r){var n=soNgay(r.lan_cuoi);return n!=null&&n>30}).length;
  $('ql-s-lau').textContent=lau;
  $('ql-s-game').textContent=tatCa.reduce(function(t,r){return t+(+r.so_game_luu||0)},0);
  $('ql-s-an').textContent=an.length;
  var dt={},dm={};ds.forEach(function(r){var t=r.tinh||'(chưa ghi)';dt[t]=(dt[t]||0)+1;var ms=cacMon(r.mon);if(!ms.length)ms=['(chưa ghi)'];ms.forEach(function(m){dm[m]=(dm[m]||0)+1})});
  veThanh('ql-b-tinh',dt);veThanh('ql-b-mon',dm,'mon');
  var y=$('ql-de-y');y.textContent='';
  var moi=ds.filter(function(r){return r.trang_thai==='Mới'}).length,ho=ds.filter(function(r){return r.trang_thai==='Cần hỗ trợ'}).length,chua=ds.filter(function(r){return!r.lan_cuoi}).length;
  [[moi,'Thầy Cô mới chưa liên hệ'],[ho,'Thầy Cô cần hỗ trợ'],[chua,'Thầy Cô đăng ký nhưng chưa thấy mở app'],[lau,'Thầy Cô lâu không mở app, có thể hỏi thăm']].forEach(function(a,i){
    if(!a[0])return;var p=el('p');p.style.margin='4px 0';var l=el('a','',a[0]+' '+a[1]);l.href='#';l.addEventListener('click',function(e){e.preventDefault();locVe(i)});p.appendChild(l);y.appendChild(p)});
  if(!y.childNodes.length)y.appendChild(el('div','mo-ta','Không có gì cần để ý. Chúc chị một ngày nhẹ nhàng.'));
}
function locVe(i){$('ql-tim').value='';$('ql-l-tinh').value='';$('ql-l-mon').value='';$('ql-l-tt').value=i===0?'Mới':i===1?'Cần hỗ trợ':'';$('ql-l-dung').value=i===2?'0':i===3?'30':'';the('ds');veDs()}
function napLoc(){
  function dien(id,vals){var s=$(id),cu=s.value;s.length=1;vals.forEach(function(v){var o=el('option','',v);o.value=v;s.appendChild(o)});s.value=cu}
  var t={},m={};ds.forEach(function(r){if(r.tinh)t[r.tinh]=1;cacMon(r.mon).forEach(function(x){m[x]=1})});
  dien('ql-l-tinh',Object.keys(t).sort());dien('ql-l-mon',Object.keys(m).sort());dien('ql-l-tt',TT);
}
function locDs(){
  var q=$('ql-tim').value.trim().toLowerCase(),t=$('ql-l-tinh').value,m=$('ql-l-mon').value,tt=$('ql-l-tt').value,du=$('ql-l-dung').value;
  return ds.filter(function(r){
    if(q&&(r.ho_ten+' '+r.truong+' '+r.lien_he+' '+r.ghi_chu).toLowerCase().indexOf(q)<0)return false;
    if(t&&r.tinh!==t)return false;
    if(m&&cacMon(r.mon).indexOf(m)<0)return false;
    if(tt&&r.trang_thai!==tt)return false;
    var n=soNgay(r.lan_cuoi);
    if(du==='7'&&!(n!=null&&n<7))return false;
    if(du==='30'&&!(n!=null&&n>30))return false;
    if(du==='0'&&r.lan_cuoi)return false;
    return true}).sort(function(a,b){var x=a[sapK],y=b[sapK];
      if(/ngay|lan_/.test(sapK)){x=(ngay(x)||0)-0;y=(ngay(y)||0)-0}
      var c=typeof x==='number'?x-y:String(x).localeCompare(String(y),'vi');return sapNguoc?-c:c});
}
function veDs(){
  var arr=locDs(),tb=$('ql-ds');tb.textContent='';
  $('ql-dem').textContent='Đang xem '+arr.length+' / '+ds.length+' Thầy Cô';
  arr.forEach(function(r){var tr=el('tr');
    [r.ho_ten,r.truong,r.tinh,r.mon,vn(r.ngay_dang_ky)].forEach(function(v){tr.appendChild(el('td','',v))});
    var n=soNgay(r.lan_cuoi);tr.appendChild(el('td',n==null?'chua':n<7?'gan':n>30?'lau':'',r.lan_cuoi?vn(r.lan_cuoi)+' ('+(n===0?'hôm nay':n+' ngày')+')':'chưa mở'));
    tr.appendChild(el('td','',r.so_ngay_dung));tr.appendChild(el('td','',r.so_game_luu));
    var td=el('td');td.appendChild(el('span','tag '+(LOP_TT[r.trang_thai]||''),r.trang_thai));if(r.ghi_chu)td.appendChild(el('div','mo-ta',r.ghi_chu));tr.appendChild(td);
    tr.addEventListener('click',function(){moHop(r)});tb.appendChild(tr)});
  if(!arr.length){var tr=el('tr'),td=el('td','mo-ta',ds.length?'Không có Thầy Cô nào khớp bộ lọc.':'Chưa có Thầy Cô đăng ký.');td.colSpan=9;tr.appendChild(td);tb.appendChild(tr)}
}
function veTat(){gop();napLoc();veTong();veDs();$('ql-luc').textContent=D.luc?'Sổ Thầy Cô · cập nhật '+new Date(D.luc).toLocaleString('vi-VN'):'Sổ Thầy Cô · chỉ người quản lý thấy'}

// ---- hộp chi tiết ----
function moHop(r){dangMo=r;$('ql-h-ten').textContent=r.ho_ten;$('ql-h-truong').textContent=[r.truong,r.tinh].filter(Boolean).join(' · ');
  var dl=$('ql-h-tt');dl.textContent='';
  [['Môn',r.mon],['Cấp',r.cap],['Liên hệ',r.lien_he],['Đăng ký',r.ngay_dang_ky],['Mở lần đầu',r.lan_dau],['Mở gần nhất',r.lan_cuoi],['Số lần mở',r.so_lan_mo],['Số ngày dùng',r.so_ngay_dung],['Game đã lưu',r.so_game_luu],['Phiên bản Skill',r.phien_ban],['Thiết bị',r.thiet_bi]].forEach(function(a){if(a[1]===''||a[1]==null)return;dl.appendChild(el('dt','',a[0]));dl.appendChild(el('dd','',a[1]))});
  var lh=$('ql-h-lh');lh.textContent='';var so=String(r.lien_he).replace(/[^\d]/g,'');
  if(/^0\d{9}$|^84\d{9}$/.test(so)){var a=el('a','nut','Mở Zalo');a.href='https://zalo.me/'+so;a.target='_blank';a.rel='noopener';lh.appendChild(a)}
  var em=String(r.lien_he).match(/[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+/);if(em){var b=el('a','nut','Soạn email');b.href='mailto:'+em[0];lh.appendChild(b)}
  var s=$('ql-h-trang');s.textContent='';TT.forEach(function(t){var o=el('option','',t);o.value=t;s.appendChild(o)});s.value=r.trang_thai;
  $('ql-h-ghi').value=r.ghi_chu;$('ql-h-bao').textContent='';
  $('ql-hop').showModal()}
$('ql-h-dong').addEventListener('click',function(){$('ql-hop').close()});
$('ql-h-luu').addEventListener('click',function(){
  var r=dangMo,tt=$('ql-h-trang').value,gc=$('ql-h-ghi').value.trim().slice(0,500),btn=$('ql-h-luu');
  btn.disabled=true;$('ql-h-bao').textContent='Đang lưu vào Sổ Thầy Cô…';
  layUrl().then(function(u){return fetch(u,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({viec:'ghi_chu',ma:ma,ma_may:r.ma_may,trang_thai:tt,ghi_chu:gc})})})
    .then(function(x){return x.json()}).then(function(j){btn.disabled=false;
      if(j&&j.ok){(D.dang_ky||[]).forEach(function(x){if(x.ma_may===r.ma_may){x.trang_thai=tt;x.ghi_chu=gc}});if(doc(K.ma))ghi(K.dl,JSON.stringify(D));veTat();$('ql-hop').close()}
      else $('ql-h-bao').textContent='Chưa lưu được: '+((j&&j.loi)||'lỗi lạ')})
    .catch(function(){btn.disabled=false;$('ql-h-bao').textContent='Chưa lưu được. Kiểm tra mạng rồi thử lại.'});
});

// ---- CSV ----
$('ql-csv').addEventListener('click',function(){
  var cot=[['ho_ten','Họ tên'],['truong','Trường'],['tinh','Tỉnh'],['mon','Môn'],['cap','Cấp'],['lien_he','Liên hệ'],['ngay_dang_ky','Ngày đăng ký'],['lan_dau','Mở lần đầu'],['lan_cuoi','Mở gần nhất'],['so_lan_mo','Số lần mở'],['so_ngay_dung','Số ngày dùng'],['so_game_luu','Game đã lưu'],['phien_ban','Phiên bản'],['trang_thai','Trạng thái'],['ghi_chu','Ghi chú']];
  function o(v){v=String(v==null?'':v);if(/^[=+\-@]/.test(v))v="'"+v;return'"'+v.replace(/"/g,'""')+'"'}
  var s='﻿'+cot.map(function(c){return o(c[1])}).join(',')+'\r\n'+locDs().map(function(r){return cot.map(function(c){return o(r[c[0]])}).join(',')}).join('\r\n');
  var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'text/csv;charset=utf-8'}));
  var d=new Date();a.download='so-thay-co-game-hoc-'+d.getFullYear()+('0'+(d.getMonth()+1)).slice(-2)+('0'+d.getDate()).slice(-2)+'.csv';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1500)});

// ---- thẻ, sắp xếp ----
function the(t){document.querySelectorAll('#ql .the-ql button').forEach(function(b){b.setAttribute('aria-selected',b.dataset.ql===t?'true':'false')});document.querySelectorAll('#ql .ql-p').forEach(function(p){p.classList.toggle('on',p.id==='ql-p-'+t)})}
document.querySelectorAll('#ql .the-ql button').forEach(function(b){b.addEventListener('click',function(){the(b.dataset.ql)})});
document.querySelectorAll('#ql th[data-k]').forEach(function(th){th.addEventListener('click',function(){var k=th.dataset.k;if(sapK===k)sapNguoc=!sapNguoc;else{sapK=k;sapNguoc=/ngay|lan_|so_/.test(k)}veDs()})});
['ql-tim','ql-l-tinh','ql-l-mon','ql-l-tt','ql-l-dung'].forEach(function(id){$(id).addEventListener('input',veDs)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!$('ql').hidden&&!$('ql-hop').open){$('ql-dong').click()}});

ganLogo();nutDau();
// Máy của chủ app (đã nhớ mã): mở app là vào thẳng bản chủ app. Bấm "Về app" thì lần mở lại trong cùng phiên ở bản Thầy Cô.
var daVeApp=false;try{daVeApp=sessionStorage.getItem('ql-ve-app')==='1'}catch(e){}
if(location.hash==='#quan-ly')theoDuoi();else if(doc(K.ma)&&!daVeApp)moKhoa();
})();
</script>
"""
