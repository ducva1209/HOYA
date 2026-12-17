# Session 01 – Kết quả phân tích P1 trên dữ liệu W50 (HPG1)

> **Nguồn:** file người dùng gửi `W50 - Raw data & charts report v2.xlsx` (2026-12-17). File raw **không** được commit; tài liệu này chỉ có số liệu tổng hợp.
>
> **Hai bộ dữ liệu trong file:**
> 1. **"600 kg MP"** – 12 MC (2PL-243~250, 253~256), PD 01-Jun → 30-Nov-2026, ExDO side A/B + FPSR theo disk.
>    - 650 kg trước 13-Aug (MC 243/244/245) hoặc trước 27-Aug (các MC khác).
>    - "600 kg −0.5 min" trên MC 246/255 từ 22-Sep, trên MC 254/256 từ 02-Oct.
>    - Không có cột slurry life / pad life.
> 2. **"Phase 3"** – 4 MC (246/254/255/256). Ref (01-Aug → 14-Sep) vs P3 (01-Oct → 19-Nov). Có ExDO side A/B, slurry #, pad life (bin 10 h), FPSR (join theo slip).
>
> **Item:** DGH / DT / DH / DBI / Other (mã GO597B-*, HPG1).
>
> Nhãn: **[Fact]** = kết quả tính trực tiếp trên dữ liệu (không hàm ý nhân quả); **[Hypothesis]**. Mọi so sánh Ref/Test là **trước/sau theo thời gian** (không ngẫu nhiên) trừ khi ghi "cùng kỳ".
>
> Công cụ: Python, statsmodels MixedLM (random intercept theo MC), REML; CI 95%. Đơn vị phân tích = disk (trung bình hai side), trừ P1-3 (hiệu A − B).

---

## 0. Cập nhật sau trả lời của người dùng (2026-12-17) – thay thế các điểm tương ứng ở §1–§5

| Câu hỏi | Trả lời | Hệ quả |
|---|---|---|
| Dữ liệu 600 kg MP (12 MC) gồm slurry nào? | **Chỉ slurry #1** | Không có pha loãng. Kết quả §2 là hiệu ứng đúng ở slurry #1: FPSR −0.034 µm, **ExDO không giảm** (+0.43 nm [−0.20; +1.06]) |
| Side A/B có cố định theo mặt trên/dưới không? | **Disk có thể bị lật ngẫu nhiên** | Side A/B không gắn với platen → **P1-3 không kiểm định được** bằng dữ liệu Microxam hiện có. Kết quả §3 không có giá trị cho giả thuyết L − U = 2·Revo. P1-3 **đóng**, trừ khi có cách đánh dấu mặt disk |
| Bin pad "40"? | 40–49 h; 15/8 áp cho pad > 40 h | Bin 40 thuộc nhóm 15/8 (không còn cần cho P1-3) |
| Các period P2-* / Ref-late / P3? | **Chỉ dùng Ref** (các test biến động nhiều) | Phân tích Phase 3 làm lại **chỉ trên Ref** (§0.1). So sánh Ref vs P3 ở §1 mục 3 chỉ còn là số liệu tham khảo của báo cáo W50, **không** dùng để kết luận |

### 0.1 Ref-only (4 MC 246/254/255/256, 01-Aug → 14-Sep-2026): ExDO và FPSR theo slurry life [Fact]

| Pad | Slurry | ExDO (nm, sheet 6.3) | N side | FPSR (µm, sheet 6.2) | N slip |
|---|---|---|---|---|---|
| < 50 h | #1 | 23.35 | 324 | 0.899 | 614 |
| < 50 h | #2–5 | 20.57 | 84 | 0.917 | 1,899 |
| < 50 h | #6–19 | 17.18 | 114 | 0.856 | 5,604 |
| < 50 h | #20–30 | 14.18 | 224 | 0.861 | 3,686 |
| ≥ 50 h | #1 | 25.19 | 176 | 0.811 | 218 |
| ≥ 50 h | #2–5 | 22.55 | 14 | 0.918 | 702 |
| ≥ 50 h | #6–19 | 20.73 | 56 | 0.900 | 1,654 |
| ≥ 50 h | #20–30 | 19.02 | 120 | 0.890 | 1,442 |

**Mô hình** (MixedLM, random intercept theo MC; đơn vị disk, chỉ disk có slurry #):

| Đại lượng | Ước lượng | 95% CI | n |
|---|---|---|---|
| ExDO theo slurry # (nm / batch), pad < 50 h | **−0.22** | [−0.36; −0.08] | 160 disk |
| ExDO theo slurry #, pad ≥ 50 h | +0.02 | [−0.18; +0.22] | 100 disk |
| FPSR theo slurry # (µm / batch), mọi pad | −0.0016 | [−0.0020; −0.0012] | 15,819 slip |
| Độ dốc slurry # của ExDO, có / không có FPSR (subset join được FPSR) | −0.14 / −0.13 | [−0.33; +0.05] / [−0.31; +0.06] | 119 disk |

**Diễn giải**
- [Fact] Trong Ref, ở pad < 50 h, ExDO giảm khoảng 9 nm từ slurry #1 đến #20–30 (23.35 → 14.18), trong khi FPSR chỉ thay đổi 0.899 → 0.861 µm (−4%). Bảng thời gian code 50 đã bù gần đủ để giữ FPSR, khớp với S02.
- [Hypothesis] Mức FPSR giảm này quá nhỏ để giải thích ~9 nm ExDO. Ngay cả khi dùng hệ số thô từ báo cáo 4M (`02` §3.6: ~1.9 nm cho ~6–7% SR), chỉ giải thích được khoảng 1 nm. Đưa FPSR vào model cũng không làm đổi độ dốc theo slurry # (−0.13 → −0.14).
- ⇒ **ExDO giảm theo slurry life ở Ref không đi qua FPSR.** Đây là thành phần "shape" do trạng thái slurry/pad, xuất hiện rõ ở pad < 50 h. Ở pad ≥ 50 h không thấy xu hướng này.
- Giới hạn: 4 MC; Ref chỉ ~6 tuần; ExDO theo slurry # được lấy mẫu không đều (tập trung ở #1, #10, #20, #30); FPSR phân giải 0.1 µm.

### 0.2 Kết luận P1 (bản cập nhật)
1. **Ở slurry #1, giảm weight 650 → 600 kg không làm giảm ExDO trong dữ liệu MP 12 MC** [Fact, trước/sau theo thời gian, có điều chỉnh item]. Kết quả này khác báo cáo 4M (10 MC, −1.9 nm) → cần đối chiếu cách chọn dữ liệu của báo cáo 4M.
2. **FPSR đo được ở mức disk không dự báo ExDO** (độ dốc ≈ 0) [Fact; có thể bị kéo về 0 do phân giải 0.1 µm].
3. **ExDO giảm theo slurry life ở Ref độc lập với FPSR** [Fact (Ref) → Hypothesis (cơ chế)]. Hiện tượng rõ ở pad < 50 h.
4. **P1-3 đóng:** side A/B không gắn với platen.

### 0.3 Hệ quả cho các bước tiếp theo
- Không dùng FPSR làm biến điều khiển duy nhất cho ExDO. Logic bù code 50 (Round 2 §4/§6) giữ vai trò **giữ SR/chất lượng surface**, **không** phải để giữ ExDO.
- Đòn bẩy cho ski-jump cuối slurry life cần nhắm vào **shape**, theo hai hướng:
  - (a) Program cuối chu kỳ (yếu tố A – sub step, áp lực), đặc biệt ở pad < 50 h và slurry #20–30.
  - (b) Trạng thái slurry/pad (S02: refresh, circulation, cơ chế clogging).
  
  ⇒ **P2-1 (yếu tố A) được giữ, phạm vi thu hẹp về slurry #20–30, pad < 50 h.** Vẫn cần safe check S1–S8 trước khi chạy.
- Cần thêm dữ liệu Ref dài hơn (nhiều tháng, nhiều MC), với ExDO theo **mọi** slurry #, để xác nhận độ dốc −0.22 nm/batch và tương tác với pad life.

---

## 1. Tóm tắt (bản gốc, trước khi có trả lời – xem §0 cho các điểm đã thay đổi)

1. **P1-1: giảm weight 650 → 600 kg (12 MC) – không thấy ExDO giảm** [Fact]. Đây là trên dữ liệu MP, đơn vị disk, có điều chỉnh item và MC.
   - FPSR: −0.034 µm [−0.050; −0.017].
   - ExDO: **+0.43 nm [−0.20; +1.06]**, không có ý nghĩa thống kê.
   - Kết quả này **khác** kết quả 10 MC trong báo cáo 4M (`02` §3.6: ExDO −1.9 nm). Phạm vi dữ liệu có thể là nguyên nhân (§2.3).
2. **ExDO gần như không đổi theo FPSR đo được ở mức disk** [Fact].
   - Trong cùng điều kiện, độ dốc = +0.5 nm/µm [−0.6; +1.6] (12 MC) và −1.0 nm/µm [−7.9; +5.9] (4 MC Ref).
   - Trung bình ExDO theo từng bin FPSR 0.5–1.2 µm nằm trong 20.7–23.0 nm (12 MC, mọi item), không có xu hướng.
   - ⇒ **Không ủng hộ** giả thuyết "FPSR là driver chính của ExDO" (`02` §4) **ở mức disk**. Lưu ý: FPSR chỉ phân giải 0.1 µm, nên độ dốc có thể bị kéo về 0 (attenuation).
3. **Kết quả ngược chiều giữa đầu và cuối slurry life (Phase 3, 4 MC, trước/sau)** [Fact]:
   - **Slurry #1** (600 kg −0.5 min), pad < 50 h: FPSR 0.899 → 0.774 µm; ExDO 23.35 → 19.78 nm. ⇒ Cùng chiều với mô hình FPSR.
   - **Slurry #20–30** (+1.5 min), pad < 50 h: FPSR 0.861 → 1.005 µm; ExDO 14.18 → **10.43** nm; NG LSL 1.34 → 3.66%. ⇒ **Ngược** mô hình FPSR: tăng removal thì ski-jump **nặng hơn**.
   - So **cùng kỳ** với các MC khác chạy Ref (Oct–Nov): FPSR 1.005 vs 0.886; ExDO 10.43 vs 12.33 nm. Chiều vẫn giữ: FPSR cao hơn, ExDO thấp hơn.
   - ⇒ [Hypothesis] Quan hệ FPSR → ExDO **phụ thuộc trạng thái slurry/pad** (tương tác với slurry life). Ở cuối slurry life, thêm thời gian polish làm edge "ski-jump" hơn. Điều này ủng hộ đề xuất của S02: ExDO cuối life có thành phần **shape** không giải thích được bằng FPSR.
4. **P1-3: không phát hiện bất đối xứng side A/B tại ranh giới đổi speed 40 h** [Fact].
   - Bước nhảy của Δ = A − B giữa pad ≤ 30 h và ≥ 50 h: +0.34 nm [−2.7; +3.4].
   - Các ranh giới giả (10/20, 20/30, 50/60, 60/70 h) cho bước nhảy cùng cỡ (−1.9 … +1.9 nm).
   - ⇒ Giả thuyết "L − U ≠ 2·Revo gây lệch hai mặt" **không được dữ liệu ủng hộ**, trong giới hạn phát hiện khoảng ±3 nm. Kết luận này còn phụ thuộc quy ước side A/B (§3.3).

---

## 2. P1-1 – Mediation weight → FPSR → ExDO (dữ liệu "600 kg MP", 12 MC)

### 2.1 Dữ liệu
- Disk có đủ hai side: 5,749.
  - 650 kg: 2,354; 600 kg: 2,552; 600 kg −0.5 min: 826; "x": 17.
- Phân tích chính: 650 vs 600 kg (n = 4,906; 12 MC). FPSR giống nhau ở side A/B trong mỗi disk (100%) → FPSR là giá trị theo disk.

### 2.2 Kết quả
| Đường | Mọi item (+ item FE) | Chỉ DGH |
|---|---|---|
| a: 600 kg → FPSR (µm) | −0.034 [−0.050; −0.017] | −0.018 [−0.041; +0.006] |
| c: tổng 600 kg → ExDO (nm) | +0.43 [−0.20; +1.06] | +0.80 [−0.13; +1.73] |
| c′: trực tiếp 600 kg → ExDO, có FPSR (nm) | +0.45 [−0.19; +1.08] | +0.81 [−0.12; +1.74] |
| b: FPSR → ExDO (nm/µm), có cond | +0.54 [−0.55; +1.64] | +0.75 [−1.14; +2.63] |
| Tỷ lệ mediation (c − c′)/c | −0.04 (bootstrap theo MC: [−0.28; +0.23]) | −0.01 |
| Cửa sổ ±4 tuần quanh ngày đổi (n = 1,797) | c = +0.86 [−0.12; +1.84]; c′ = +0.88 | — |

**ExDO trung bình theo bin FPSR** (mọi item; nm):

| FPSR (µm) | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1.0 | 1.1 | 1.2 |
|---|---|---|---|---|---|---|---|---|
| 650 kg | 22.7 | 21.4 | 22.3 | 20.8 | 22.3 | 21.4 | 22.4 | 23.0 |
| 600 kg | 21.3 | 21.7 | 20.8 | 21.1 | 20.7 | 21.8 | 23.0 | 21.4 |

### 2.3 Giới hạn (quan trọng khi diễn giải)
1. **Phạm vi slurry life chưa rõ.** File gốc tên là "Slurry 1 weight 600kg", nhưng sheet raw **không có cột slurry #**.
   - Nếu dữ liệu gồm mọi slurry life, trong khi 600 kg chỉ áp cho slurry #1, thì hiệu ứng bị **pha loãng**.
   - Điều này có thể giải thích vì sao FPSR chỉ giảm 0.034 µm thay vì cỡ −6~8% ở slurry #1 (`02`).
   - **Cần người dùng xác nhận.**
2. **Trước/sau theo thời gian:** item mix thay đổi giữa hai giai đoạn (vd DH: ExDO ~11–14 nm so với DGH ~24 nm, theo sheet 4.7). Đã điều chỉnh item bằng fixed effect, nhưng vẫn còn nhiễu theo mùa và pad/slurry lot.
3. **FPSR phân giải 0.1 µm** ("QC stock removal"): sai số đo ở X làm độ dốc b bị kéo về 0. Do đó b ≈ 0 **không chứng minh** FPSR không có tác dụng. Nó chỉ cho thấy FPSR **đo được ở mức disk** không dự báo được ExDO.

---

## 3. P1-3 – Δ side A/B theo pad life (dữ liệu "Phase 3", 4 MC)

### 3.1 Dữ liệu
- 1,365 disk có cả hai side; pad life theo bin 10 h (0–90).
- Ref D20: speed 15/11 khi pad < 40 h, 15/8 khi pad > 40 h.
- Bin "40" bị **loại** khỏi phép so chính vì không rõ thuộc nhóm nào.

### 3.2 Kết quả [Fact]
| Pad bin (h) | 0 | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| n | 219 | 187 | 182 | 156 | 132 | 142 | 113 | 96 | 82 | 56 |
| Δ = A − B (nm) | +1.32 | +0.72 | +0.53 | −0.07 | −0.52 | −0.06 | −1.57 | +0.56 | −0.76 | −0.68 |

| Phép so | Bước nhảy Δ (nm) | 95% CI |
|---|---|---|
| ≥ 50 h vs ≤ 30 h (có pad tuyến tính, slurry grp, period) | +0.34 | [−2.71; +3.39] |
| Đối chứng âm: ExDO trung bình (A+B)/2, cùng model | −0.54 | [−3.41; +2.32] |
| Hẹp: 30 vs 50 h | +2.28 | [−0.61; +5.17] |
| Ranh giới giả 10/20 · 20/30 · 50/60 · 60/70 h | +0.07 · −0.68 · −1.85 · +1.93 | đều chứa 0 |

- SD của Δ = 11.3 nm; tương quan A–B = 0.59 → chênh lệch giữa hai side của cùng disk là lớn.
- Bước nhảy tại 40 h không khác các ranh giới giả.

### 3.3 Giới hạn
- **Quy ước side A/B ↔ upper/lower chưa được xác nhận.** Nếu disk bị lật ngẫu nhiên khi đo, phép thử này không thể phát hiện bất đối xứng theo platen → kết luận "không có tín hiệu" chỉ có giá trị khi quy ước là cố định.
- Pad life theo bin 10 h → ranh giới 40 h bị làm mờ.
- Speed được suy ra theo rule D20, không có program log.

---

## 4. Hệ quả cho Session 2 (đề xuất, chưa phải kết luận)
| # | Hệ quả | Mức |
|---|---|---|
| 1 | Mô hình "ExDO = f(FPSR)" (W37, `02`) **không đủ** để thiết kế program. Ở mức disk, FPSR đo được không dự báo ExDO; hiệu ứng của thời gian polish **đổi dấu** giữa slurry #1 và #20–30 | Fact (dữ liệu) + Hypothesis (diễn giải) |
| 2 | Ski-jump cuối slurry life **không xử lý được bằng cách thêm thời gian code 50** (+1.5 min làm ExDO giảm thêm, NG LSL tăng, cả so với cùng kỳ) | Fact (4 MC, trước/sau + cùng kỳ) |
| 3 | Hướng cho cuối slurry life: đòn bẩy **shape** (áp lực cuối chu kỳ – sub step / yếu tố A) hoặc trạng thái slurry/pad (S02: refresh, circulation). Đây là cơ sở để **giữ P2-1 (yếu tố A)** nhưng tập trung vào bin slurry 20–30 | Hypothesis |
| 4 | Logic bù P-time code 50 (§4/§6 Round 2) vẫn đúng **cho mục tiêu giữ FPSR**. Nhưng **không được dùng để kỳ vọng giữ ExDO** ở cuối slurry life | Hypothesis |
| 5 | P1-3 (L − U = 2·Revo) **hạ ưu tiên** nếu người dùng xác nhận quy ước side A/B là cố định | — |

## 5. Câu hỏi cho người dùng
1. Dữ liệu "600 kg MP" (12 MC) gồm **mọi slurry life** hay chỉ **slurry #1**?
2. Quy ước side A/B khi đo Microxam: cố định theo mặt upper/lower hay ngẫu nhiên?
3. Bin pad life "40" là 40–49 h? Program đổi sang 15/8 đúng tại 40 h?
4. Các period P2-start / P2-trans / P2-Cond1 (+1.0 min) / P2-Cond2 (+1.5 min) / Ref-late trong Phase 3 là gì (MC nào, thay đổi gì)? Session 01 hiện chỉ dùng Ref và P3 cho so sánh chính.
