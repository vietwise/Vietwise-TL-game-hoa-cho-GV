/**
 * Máy tạo game của Trợ lý Game-học (Cloudflare Worker, một tệp, dán thẳng vào trình sửa của Cloudflare).
 *
 * App Thầy Cô gửi phiếu giao việc + ảnh trang sách tới đây. Máy này giữ khóa Claude Console của Vietwise
 * (không bao giờ nằm trong app), gọi Claude với Skill game-hoc-vietwise làm lời dặn hệ thống, rồi trả JSON game.
 * App tự dựng trang chơi từ trình chơi có khối ghi nguồn Vietwise và lưu vào "Game của tôi".
 *
 * Cài đặt: xem may-chu/HUONG-DAN-CAI.md. Tóm tắt các thiết lập (Settings > Variables and Secrets / Bindings):
 *   ANTHROPIC_API_KEY  (Secret, bắt buộc)  khóa API tạo trong Claude Console
 *   SO_DEM             (KV namespace binding, bắt buộc)  sổ đếm số game theo máy, theo ngày, theo tháng
 *   GIOI_HAN_MAY       mặc định 5     số game (tạo + sửa) một máy được làm mỗi ngày
 *   GIOI_HAN_NGAY      mặc định 100   tổng số game cả hệ thống mỗi ngày
 *   GIOI_HAN_THANG_USD mặc định 100   ước tính chi phí tối đa mỗi tháng (USD); chạm mức thì tạm dừng tới tháng sau
 *   MO_HINH            mặc định claude-opus-5-5 (có thể đổi claude-sonnet-5-5 để rẻ khoảng một nửa)
 *   MUC_NGHI           mặc định medium (low, medium, high)
 *   BAT                đặt 0 để tạm tắt tạo game (app quay về cách dán vào Claude)
 *   NGUON_CHO_PHEP     mặc định https://vietwise.github.io (địa chỉ app được gọi máy này, cách nhau dấu phẩy)
 *   TY_GIA             mặc định 26000 (đồng cho 1 USD), để app hiện "Vietwise tài trợ khoảng ... đồng"
 *   SO_THAY_CO, KHOA_SO  (không bắt buộc) địa chỉ /exec của Sổ Thầy Cô và khóa KHOA_TAO_GAME, để ghi mỗi lần tạo game vào Sheet
 */

const HE_THONG_URL = 'https://vietwise.github.io/Vietwise-TL-game-hoa-cho-GV/tao-game/he-thong.json';
const NGUON_MAC_DINH = 'https://vietwise.github.io';
// Giá USD cho 1 triệu token: [vào, ra, đọc cache, ghi cache]. Chỉ để ước tính chi phí và chặn theo tháng.
const GIA = {
  'claude-opus-5-5': [4, 20, 0.2, 5],
  'claude-sonnet-5-5': [2, 10, 0.1, 2.5],
  'claude-haiku-5-5': [0.1, 0.5, 0.01, 0.125],
};
const CO_FALLBACK = ['claude-opus-5-5', 'claude-sonnet-5-5'];
const LOAI = { 'game mở tiết': 'mo-tiet', 'game ôn bài': 'on-bai', 'game Sách là Thầy': 'sach-la-thay' };
const ANH_KIEU = ['image/jpeg', 'image/png', 'image/webp'];

let heThongNho = null, heThongLuc = 0;

function soNguyen(v, md) { const n = parseInt(v, 10); return Number.isFinite(n) && n >= 0 ? n : md; }
function chu(v, n) { return String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, ' ').trim().slice(0, n); }
function ngayVN() { return new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }
function dong(o) { return JSON.stringify(o) + '\n'; }
function traLoi(o, cors, status) {
  return new Response(dong(o), { status: status || 200, headers: Object.assign({ 'Content-Type': 'application/x-ndjson; charset=utf-8' }, cors) });
}

async function layHeThong() {
  if (heThongNho && Date.now() - heThongLuc < 10 * 60e3) return heThongNho;
  const r = await fetch(HE_THONG_URL, { cf: { cacheTtl: 600 } });
  if (!r.ok) { if (heThongNho) return heThongNho; throw new Error('he-thong ' + r.status); }
  const j = await r.json();
  if (!j || typeof j.chung !== 'string' || !j.vi_du) throw new Error('he-thong hỏng');
  heThongNho = j; heThongLuc = Date.now();
  return j;
}

function phieuThanhChu(p, soAnh) {
  const L = ['PHIẾU GIAO VIỆC CỦA THẦY CÔ'];
  L.push('- Loại game: ' + (p.loai || 'chưa chọn, nhờ Trợ lý chọn loại hợp với bài'));
  L.push('- Môn: ' + p.mon);
  L.push('- Lớp: ' + p.lop);
  L.push('- Bài: ' + p.bai);
  if (p.sach) L.push('- Sách và phần đọc: ' + p.sach);
  if (p.si) L.push('- Sĩ số lớp: ' + p.si + ' học sinh');
  if (p.muc) L.push('- Level: ' + p.muc);
  if (p.phu) L.push('- Nội dung phụ muốn lồng vào: ' + p.phu);
  if (p.nhanra) L.push('- Điều Thầy Cô muốn học sinh nhận ra: ' + p.nhanra);
  if (p.ghichu) L.push('- Ghi chú của Thầy Cô: ' + p.ghichu);
  L.push('- Ảnh trang sách gửi kèm: ' + soAnh + ' ảnh, theo thứ tự trang.');
  L.push('');
  L.push('Hãy tạo game theo Skill và trả về đúng một đối tượng JSON.');
  return L.join('\n');
}

function docJson(t) {
  const a = t.indexOf('{'), b = t.lastIndexOf('}');
  if (a < 0 || b <= a) return null;
  try { return JSON.parse(t.slice(a, b + 1)); } catch (e) { return null; }
}

export default {
  async fetch(req, env, ctx) {
    const nguon = req.headers.get('Origin') || '';
    const cho = (env.NGUON_CHO_PHEP || NGUON_MAC_DINH).split(',').map(s => s.trim()).filter(Boolean);
    const dungNguon = cho.includes(nguon);
    const cors = {
      'Access-Control-Allow-Origin': dungNguon ? nguon : cho[0],
      'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Access-Control-Max-Age': '86400',
      'Vary': 'Origin',
    };
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });

    const gioiMay = soNguyen(env.GIOI_HAN_MAY, 5);
    const gioiNgay = soNguyen(env.GIOI_HAN_NGAY, 100);
    const gioiThang = Number(env.GIOI_HAN_THANG_USD || 100);
    const bat = env.BAT !== '0' && !!env.ANTHROPIC_API_KEY && !!env.SO_DEM;
    const ngay = ngayVN(), thang = ngay.slice(0, 7);
    const KV = env.SO_DEM;

    if (req.method === 'GET') {
      const ma = new URL(req.url).searchParams.get('ma_may') || '';
      let conLai = null;
      if (bat && /^[A-Za-z0-9_-]{8,40}$/.test(ma)) conLai = Math.max(0, gioiMay - (soNguyen(await KV.get('may:' + ma + ':' + ngay), 0)));
      return traLoi({ ok: true, ten: 'Máy tạo game Game-học', bat, con_lai: conLai, moi_ngay: gioiMay }, cors);
    }
    if (req.method !== 'POST') return traLoi({ ok: false, loi: 'Cách gọi không đúng.' }, cors, 405);
    if (!dungNguon) return traLoi({ ok: false, loi: 'Máy tạo game chỉ nhận yêu cầu từ app Trợ lý Game-học.' }, cors, 403);
    if (!bat) return traLoi({ ok: false, tat: true, loi: 'Trợ lý đang tạm nghỉ tạo game trong app. Thầy Cô dùng cách dán phiếu vào Claude ở bên dưới nhé.' }, cors, 503);
    if (+(req.headers.get('Content-Length') || 0) > 25e6) return traLoi({ ok: false, loi: 'Ảnh gửi lên quá nặng. Thầy Cô bớt số ảnh nhé.' }, cors, 413);

    let d;
    try { d = JSON.parse(await req.text()); } catch (e) { return traLoi({ ok: false, loi: 'Phiếu gửi lên bị lỗi, Thầy Cô thử lại nhé.' }, cors, 400); }
    const maMay = String(d.ma_may || '');
    if (!/^[A-Za-z0-9_-]{8,40}$/.test(maMay)) return traLoi({ ok: false, loi: 'Thiếu mã máy, Thầy Cô tải lại app nhé.' }, cors, 400);

    // Dựng nội dung gửi Claude
    let loai = '', noiDung, ghi = { kieu: d.viec, so_anh: 0, loai: '', mon: '', lop: '' };
    if (d.viec === 'tao') {
      const p0 = d.phieu || {};
      const p = {
        loai: LOAI[p0.loai] ? p0.loai : '', mon: chu(p0.mon, 60), lop: chu(p0.lop, 4), bai: chu(p0.bai, 160), sach: chu(p0.sach, 160),
        si: chu(p0.si, 4), muc: chu(p0.muc, 80), phu: chu(p0.phu, 600), nhanra: chu(p0.nhanra, 400), ghichu: chu(p0.ghichu, 600),
      };
      if (!p.mon || !p.lop || !p.bai) return traLoi({ ok: false, loi: 'Phiếu còn thiếu môn, lớp hoặc bài.' }, cors, 400);
      const anh = Array.isArray(d.anh) ? d.anh : [];
      if (anh.length < 1 || anh.length > 12) return traLoi({ ok: false, loi: 'Cần từ 1 đến 12 ảnh trang sách.' }, cors, 400);
      for (const a of anh) {
        if (!a || !ANH_KIEU.includes(a.kieu) || typeof a.du_lieu !== 'string' || a.du_lieu.length > 3e6 || !/^[A-Za-z0-9+/=]+$/.test(a.du_lieu.slice(0, 200)))
          return traLoi({ ok: false, loi: 'Có ảnh không đọc được. Thầy Cô chọn lại ảnh nhé.' }, cors, 400);
      }
      loai = LOAI[p.loai] || '';
      noiDung = anh.map(a => ({ type: 'image', source: { type: 'base64', media_type: a.kieu, data: a.du_lieu } }));
      noiDung.push({ type: 'text', text: phieuThanhChu(p, anh.length) });
      ghi = { kieu: 'tao', so_anh: anh.length, loai: loai || 'goi-y', mon: p.mon, lop: p.lop };
    } else if (d.viec === 'sua') {
      const g = d.game, yc = chu(d.yeu_cau, 1000);
      const gs = g && typeof g === 'object' ? JSON.stringify(g) : '';
      if (!gs || gs.length > 80000) return traLoi({ ok: false, loi: 'Không đọc được game cần sửa.' }, cors, 400);
      if (!yc) return traLoi({ ok: false, loi: 'Thầy Cô ghi điều muốn sửa nhé.' }, cors, 400);
      loai = ['mo-tiet', 'on-bai', 'sach-la-thay'].includes(g.loai) ? g.loai : '';
      noiDung = [{ type: 'text', text: 'GAME HIỆN TẠI:\n' + gs + '\n\nTHẦY CÔ NHỜ SỬA:\n' + yc + '\n\nSửa đúng điều Thầy Cô nhờ, giữ nguyên phần còn lại, trả về JSON đầy đủ của game đã sửa.' }];
      ghi = { kieu: 'sua', so_anh: 0, loai, mon: chu(g.mon, 60), lop: chu(g.lop, 4) };
    } else {
      return traLoi({ ok: false, loi: 'Việc này app chưa làm được.' }, cors, 400);
    }

    // Giới hạn chống lạm dụng (Thầy Cô dùng miễn phí, Vietwise trả phí Claude)
    const kMay = 'may:' + maMay + ':' + ngay, kNgay = 'ngay:' + ngay, kThang = 'thang:' + thang, kGameThang = 'game:' + thang;
    const [dMay, dNgay, cThang] = await Promise.all([KV.get(kMay), KV.get(kNgay), KV.get(kThang)]);
    const nMay = soNguyen(dMay, 0), nNgay = soNguyen(dNgay, 0), usdThang = Number(cThang || 0);
    if (nMay >= gioiMay) return traLoi({ ok: false, het: true, con_lai: 0, loi: 'Hôm nay máy này đã tạo đủ ' + gioiMay + ' game. Mai Thầy Cô tạo tiếp nhé, hoặc dùng cách dán phiếu vào Claude ở bên dưới.' }, cors, 429);
    if (nNgay >= gioiNgay || usdThang >= gioiThang) return traLoi({ ok: false, het: true, loi: 'Hôm nay Trợ lý đã soạn rất nhiều game nên tạm nghỉ. Thầy Cô dùng cách dán phiếu vào Claude ở bên dưới, hoặc quay lại vào ngày mai nhé.' }, cors, 429);
    await Promise.all([
      KV.put(kMay, String(nMay + 1), { expirationTtl: 3 * 86400 }),
      KV.put(kNgay, String(nNgay + 1), { expirationTtl: 3 * 86400 }),
    ]);
    const conLai = gioiMay - nMay - 1;

    let heThong;
    try { heThong = await layHeThong(); } catch (e) {
      await KV.put(kMay, String(nMay), { expirationTtl: 3 * 86400 });
      return traLoi({ ok: false, loi: 'Trợ lý chưa mở được Skill Game-học. Thầy Cô thử lại sau ít phút nhé.' }, cors, 503);
    }
    const viDu = heThong.vi_du[loai] || heThong.vi_du[''] || '';
    const moHinh = env.MO_HINH || 'claude-opus-5-5';
    const than = {
      model: moHinh,
      max_tokens: 32000,
      stream: true,
      thinking: { type: 'adaptive' },
      output_config: { effort: env.MUC_NGHI || 'medium' },
      system: [
        { type: 'text', text: heThong.chung, cache_control: { type: 'ephemeral' } },
        { type: 'text', text: viDu, cache_control: { type: 'ephemeral' } },
      ],
      messages: [{ role: 'user', content: noiDung }],
    };
    const dau = { 'content-type': 'application/json', 'x-api-key': env.ANTHROPIC_API_KEY, 'anthropic-version': '2026-10-21' };
    if (CO_FALLBACK.includes(moHinh)) { than.fallbacks = 'default'; dau['anthropic-beta'] = 'server-side-fallback-2026-07-01'; }

    const { readable, writable } = new TransformStream();
    const w = writable.getWriter(), ma = new TextEncoder();
    const viet = o => w.write(ma.encode(dong(o))).catch(() => {});

    const lam = async () => {
      let song = setInterval(() => viet({ song: 1 }), 15000);
      let text = '', vao = 0, ghiCache = 0, docCache = 0, ra = 0, dung = '', ketQua = 'loi', guiLuc = 0;
      const gia = GIA[moHinh] || GIA['claude-opus-5-5'];
      const tinhUsd = () => (vao * gia[0] + ra * gia[1] + docCache * gia[2] + ghiCache * gia[3]) / 1e6;
      try {
        viet({ buoc: 'doc', con_lai: conLai });
        const r = await fetch('https://api.anthropic.com/v1/messages', { method: 'POST', headers: dau, body: JSON.stringify(than) });
        if (!r.ok || !r.body) {
          const loiApi = await r.text().catch(() => '');
          console.log('Claude API lỗi', r.status, loiApi.slice(0, 500));
          await KV.put(kMay, String(nMay), { expirationTtl: 3 * 86400 });
          ketQua = 'api-' + r.status;
          viet({ ok: false, loi: r.status === 429 || r.status === 529 ? 'Trợ lý đang bận, Thầy Cô thử lại sau ít phút nhé.' : 'Trợ lý gặp lỗi khi soạn game (mã ' + r.status + '). Thầy Cô thử lại sau nhé.' });
          return;
        }
        const rd = r.body.getReader(), giai = new TextDecoder();
        let dem = '';
        for (;;) {
          const x = await rd.read();
          if (x.done) break;
          dem += giai.decode(x.value, { stream: true });
          let i;
          while ((i = dem.indexOf('\n\n')) >= 0) {
            const su = dem.slice(0, i); dem = dem.slice(i + 2);
            const dl = su.split('\n').filter(l => l.startsWith('data:')).map(l => l.slice(5).trim()).join('');
            if (!dl) continue;
            let e; try { e = JSON.parse(dl); } catch (_) { continue; }
            if (e.type === 'message_start' && e.message && e.message.usage) {
              const u = e.message.usage; vao += u.input_tokens || 0; ghiCache += u.cache_creation_input_tokens || 0; docCache += u.cache_read_input_tokens || 0;
            } else if (e.type === 'content_block_delta' && e.delta && e.delta.type === 'text_delta') {
              text += e.delta.text;
              if (Date.now() - guiLuc > 1200) { guiLuc = Date.now(); viet({ buoc: 'viet', chu: text.length }); }
            } else if (e.type === 'message_delta') {
              if (e.delta && e.delta.stop_reason) dung = e.delta.stop_reason;
              if (e.usage && e.usage.output_tokens) ra = e.usage.output_tokens;
            } else if (e.type === 'error') {
              dung = 'error'; console.log('Claude stream lỗi', JSON.stringify(e).slice(0, 500));
            }
          }
        }
        if (dung === 'refusal') { ketQua = 'tu-choi'; viet({ ok: false, loi: 'Trợ lý không soạn được game cho nội dung này. Thầy Cô thử ảnh trang sách khác nhé.' }); return; }
        if (dung === 'max_tokens') { ketQua = 'qua-dai'; viet({ ok: false, loi: 'Game dài quá nên Trợ lý chưa viết xong. Thầy Cô thử bớt yêu cầu (ví dụ không chia 4 level) nhé.' }); return; }
        if (dung !== 'end_turn') { ketQua = 'dut-' + (dung || 'mat-ket-noi'); viet({ ok: false, loi: 'Trợ lý bị ngắt giữa chừng. Thầy Cô thử lại nhé.' }); return; }
        const g = docJson(text);
        if (!g) { ketQua = 'json-hong'; viet({ ok: false, loi: 'Trợ lý trả về chưa đúng khuôn game. Thầy Cô bấm tạo lại nhé.' }); return; }
        if (g.loi && !g.loai) { ketQua = 'gv-can-sua'; viet({ ok: false, loi: chu(g.loi, 400) }); return; }
        ketQua = 'ok';
        const usdNay = tinhUsd(), tyGia = Number(env.TY_GIA || 26000);
        viet({ ok: true, xong: true, game: g, con_lai: conLai, chi_phi_usd: +usdNay.toFixed(3), chi_phi_dong: Math.round(usdNay * tyGia / 100) * 100,
          thang_game: soNguyen(await KV.get(kGameThang), 0) + 1, thang_usd: +(Number((await KV.get(kThang)) || 0) + usdNay).toFixed(2) });
      } catch (err) {
        console.log('lỗi máy tạo game', String(err && err.stack || err));
        ketQua = 'loi-may';
        viet({ ok: false, loi: 'Mất kết nối với Trợ lý. Thầy Cô thử lại nhé.' });
      } finally {
        clearInterval(song);
        await w.close().catch(() => {});
        const usd = tinhUsd();
        if (ketQua === 'ok') await KV.put(kGameThang, String(soNguyen(await KV.get(kGameThang), 0) + 1), { expirationTtl: 40 * 86400 });
        if (usd > 0) {
          const cu = Number((await KV.get(kThang)) || 0);
          await KV.put(kThang, (cu + usd).toFixed(4), { expirationTtl: 40 * 86400 });
        }
        if (env.SO_THAY_CO && env.KHOA_SO) {
          await fetch(env.SO_THAY_CO, {
            method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' },
            body: JSON.stringify(Object.assign({ viec: 'tao_game', khoa: env.KHOA_SO, ma_may: maMay, mo_hinh: moHinh,
              token_vao: vao + ghiCache + docCache, token_ra: ra, usd: usd.toFixed(4), ket_qua: ketQua }, ghi)),
          }).catch(() => {});
        }
      }
    };
    ctx.waitUntil(lam());
    return new Response(readable, { headers: Object.assign({ 'Content-Type': 'application/x-ndjson; charset=utf-8', 'Cache-Control': 'no-store' }, cors) });
  },
};
