# Session 01 – FP Program Research · ROUND 1 REPORT

> Phạm vi: D01–D12 (FP/PP Program) + D18 (Common, chỉ xét ảnh hưởng tới program/edge/FPSR), kết hợp với `S2_FP_Program_Edge_Defect.md` và deck v20 (`docs/input/RS-F_New_Polishing_program_v20.pptx`, ký hiệu **DK#**).
> Nguồn: digest của Master (`docs/kb/Drive_1RSz_Document_Digest.md`, commit 27876d5). Ngoài ra, Session 01 đã **đọc lại file gốc trên Drive** cho D01, D03, D04, D05, D06, D09, D10, D11, D12 để kiểm tra cỡ mẫu và điều kiện. D02, D07, D08, D18 chỉ dùng digest (ghi chú *(digest)*).
> Nhãn: **[Fact]** = số liệu/kết luận có trong tài liệu HOYA (chép đúng như báo cáo ghi; *không* hàm ý nhân quả); **[Hypothesis]** = giả thuyết có cơ sở; **[New idea]** = ý tưởng mới chưa có dữ liệu. Tương ứng với hệ cũ: Fact ≈ CF, Hypothesis ≈ SH, cần test ≈ EV.
> Không có thông số test mới nào trong báo cáo này. Mọi mức được nhắc tới đều đã chạy trong tài liệu HOYA.

---

## 0. Baseline (Ref) – cập nhật theo chỉ định của người dùng

**Ref chuẩn = D20** `20250701 HPG1 condition (15,11).xlsx` (RS-F V1 Hamai, HPG1), trích xuất tại `docs/kb/HPG1_Ref_Condition.md` (branch Master). Người dùng xác nhận speed theo pad life.

| Bước D20 | M code | Time | kg | Lower/Upper (pad < 40 h / > 40 h) |
|---|---|---|---|---|
| 03 | 03 | 0:10 | 100 | 15/8 |
| 04–05 (main) | 00 / 50 | 0:10 + biến thiên theo slurry life | 650 | **15/11 / 15/8** |
| 06 | 32 | 2:00 | 650 | 15/11 / 15/8 |
| 07 | 09 | 0:10 | 170 | 15/11 / 15/8 |
| 08 | 11 | 0:04 | 100 | **8/10** |
| Revo/Rota | — | — | — | 2/−3 |

P-time theo slurry life: 6.5 → 6 → 6.5 → 7 → 7.5 → 8 min, trung bình 7.02. SR target 0.8 µm (LSL 0.3). Pad SH02N, tối đa 70 h. Slurry có additive PC2508C-X3 (slurry khóa trong S2 → covariate cố định).

Các program khác trong tài liệu **không phải Ref HPG1**. Chúng được giữ làm "program đã chạy" và ghi rõ item/line:

| Mã | Nguồn | Item / line | Sau main 650 kg | End step | Speed main |
|---|---|---|---|---|---|
| **R1** | DK9 – Ref của deck v20 | **H10-GD7S, HLAO**, 3 MC 2PL-1801/02/03 | 0:03 + 2:00 @ **550 kg** | 100 kg **4/15** | 15/8 |
| **R2** | `01` §2.2 (13.Aug.2026) | H10-GD7S, VA | M32 2:00 @ 650 kg | M09 170 kg 8/11 (4/8) → 100 kg 4/5 | 15/11 (15/8) |
| **R3** | D11 W25 Ref | H10-GD7S, FPVB, Line 1/2/4 | M32 2:00 @ 650 kg | 170 kg **4/8** → 100 kg 4/5 (Test: 8/10) | 15/8 |

- [Fact] D20 (HPG1) và R2/R3 có cùng khung "650 kg → M32 2:00 650 kg → M09 170 kg". Khác biệt nằm ở speed của bước 170 kg và bước 100 kg.
- [Fact] D20 bước 08 (code 11, 100 kg) = **8/10**. Giá trị này trùng bảng "Current" của D12 (bước 8, 8/10). D12 mô tả việc "refer HPG1 condition cho GD7S".
- [Hypothesis] ⇒ Ở D12, bảng có 8/10 nhiều khả năng là **điều kiện HPG1 được đem áp cho GD7S**, còn 4/8 là điều kiện GD7S cũ. Nhãn "Current/New" trong D12 có thể bị đảo. Vẫn cần người dùng xác nhận.
- **Hệ quả cho đánh giá deck v20:** Cond 4 được so với **R1 (GD7S, HLAO)**, không phải D20. Mọi số "Cond 4 vs Ref" (DK11–19) là so sánh **nội bộ deck**, giữ nguyên giá trị như dữ liệu quan sát. Tuy nhiên:
  1. Chúng **không** mô tả chênh lệch so với Ref HPG1 (khác item và line).
  2. Muốn áp Cond 4 cho HPG1, khối thay đổi thực tế so với D20 sẽ là:
     - 650 kg M32 2:00 → **450 kg** 2:00 (−31%);
     - bỏ bước 170 kg;
     - end step 100 kg 8/10 → chuỗi 300 kg 10/4 → 100 kg 8/10 → 4/5;
     - speed main 15/11 hoặc 15/8 → 15/9.
     
     Mức thay đổi này **lớn hơn** so với R1 (550 → 450 kg, −18%). Đây là **program chưa từng chạy trên HPG1** [Fact: không có tài liệu nào].

---

## 1. Phân tích từng tài liệu (điều kiện, cỡ mẫu, kết quả, mức tin cậy)

Thang tin cậy (đánh giá của Session 01):
- **H** = nhiều MC/line, n lớn, có Ref cùng kỳ.
- **M** = ≥ 2 MC hoặc mass, nhưng Ref khác kỳ/khác MC.
- **L** = 1 MC hoặc 1 pad life, hoặc ≤ 2 batch, hoặc chỉ đánh giá bằng ký hiệu O/Δ, không có thống kê.

| Mã | Process / item / site / MC | Thay đổi (Ref → Test) | Cỡ mẫu | Kết quả chính [Fact] | Tin cậy | Ghi chú tương đương |
|---|---|---|---|---|---|---|
| D01 W12 | **PP (RS-P)**, HPG1, V1 | Ref đã có sub step 2 min (slu 1–12). Test: 1 / 2 / 4 min theo slu 1–5 / 6–9 / 10–12 (tổng 2.0833 min/B) | 1 MC; sim 1 MC slu 1–12 | Sim: không có sub step thì ExDO variation xấu hơn ở mọi slurry life. Test: variation **xấu hơn** ở đầu slurry life (1 min), **tốt hơn** ở cuối (4 min); FP ExDO tốt hơn ở slu 10–12; FP ROR Δ. Báo cáo kết luận "not improve" → stop | L | **Item code Ref (GO597B-DA) ≠ Test (DG97O5H07)**; Ref qty "---" (không ghi) |
| D02 W17 *(digest)* | PP, H10-GD7S | 600 → 650 kg (21.3 → 23.1 kPa), 19/11, 4/−4 | (digest không ghi) | Prate +5%, P-time −0.8 min, capacity +1.7 B. PP ExDO Std/Cpk xấu hơn ("Acceptable"); **FP ExDO NG USL & LSL tăng**; Scuff 1P cao hơn | M? | Đã áp dụng 100% |
| D03 W19 | PP, HPG1, V1 | Revo/Rota 4/−4 → 4/4; (4/−2, 2/−4 @17/13: "Wait", không có kết quả) | 1 pad life / điều kiện | 4/4: PP & FP ExDO variation **O**; Prate Δ; Dub off cao hơn Ref ~2.5 nm | L | Item code Ref ≠ Test; Ref qty "---" |
| D04 W20 | như D03 | Lặp lại 4/4 | 1 pad life | ExDO **Δ** ("not clear tendency"); FP ExDO & ROR Δ | L | Giống D03 |
| D05 W49 RS-P | PP, HPG1 (P10: 600 kg main 19/11 → 264 kg 17/11 → 100 kg 8/5; 4/−4) | Sim 1: main step 5/10/15/20 min (không sub step). Sim 2: chỉ sub step 1/2/3/4 min. Multi-step (main + sub lặp) ± tối ưu weight/speed | Sim: n không ghi; verify 30 B; test 1 MC × 15 B | Sim 1: main dài hơn → ExDO ski-jump hơn. Sim 2: sub step cải thiện ski-jump rõ, **tăng thời gian sub step không có xu hướng rõ**. Multi-step: PP & FP ski-jump O, Dub off O, FP ROR Δ; **Prate −4~9%, P-time +1.3–1.5 min** | L | Item code Ref (GO597B-DG) ≠ Test (DG97O5H05) |
| D06 W49 PP H10 | **PP**, H10-GD7S (theo nền STX/GD7S), Hamai, SUS, 40 pcs/batch, slurry 14.3% | Sub step: Ref 4 min chỉ slu 1 → Test 4 min / 6 min cho slu 1–5 | 1 pad life / test | PP & FP ExDO O, **không có FP NG LSL**; PP Prate −5~7%; capacity **−2 B / −1.3 B** (kết luận ghi "2B & 3B" → không nhất quán) | L | Đây là **report V1 PE 4-Dec-2024** mà DK6 trích dẫn (xem §3.4) |
| D07 W23 *(digest)* | PP, H10-GD7S, **VA** | (a) cooling In→Out + 24 °C; (b) 600 → 650 kg | (a) 5 MC; (b) 1 MC × 1 pad life | (a) Prate +8~9%, capacity +1.8/+2.7 B, DO/ExDO Δ, parallel/TN diff +8~17%. (b) Prate +5%, capacity ~+1 B, PP ExDO Std xấu hơn, roll-off cao cuối slurry life, FP DO/ExDO std xấu hơn ("Acceptable") | (a) M, (b) L | VA vs VB |
| D08 W10 *(digest)* | **FP**, H10, V1 | 15/11 6.5' → 15/8 7' / 10/6 7.5'; bảng hướng khác (weight 650 → 330, 2-step stop-polish, dressing) | 2 MC (MC232/233/249 nêu trong %) | Prate X (~−8.15%); HMS OD −3.7~13.7%, SectorMax OD −17~22%; DO/ExDO Δ. Weight 650 → 330 kg: OD rough "no tendency" | M/L | Bảng V1 vs V2 rất hữu ích (§3.5) |
| D09 W15 | **FP**, H10, V1 | Mass: 15/8 6.5' cho pad > 40 h. Sim: 2-step (15/11 → 15/8) với 25% hoặc 75% thời gian low speed | Sim **1 MC, pad > 70 h, 2 batch/điều kiện**; bảng kết quả không ghi n | Mass: OD rough NG ~5.4% → 0%, capacity −1 B (so với −3 B nếu áp toàn pad life). 15/8 Prate ~−9% (slide 6), −8.77% (slide 10). 2-step 4'+2': SR & Prate Δ vs 15/11 Ref; SectorMax OD **O 20–25%** vs 15/11; DO/ExDO Δ; OSA/Z-channel Δ. **SectorMax OD có xu hướng tăng khi giảm thời gian low speed** | L (sim) / M (mass) | — |
| D10 W51 | **FP**, H10, V1 (Line 4 được nhắc) | 2-step (6.5') vs "Ref 1 step" (7') | Mass test; n không ghi | SR +4.52%, Prate **+13.91% (pad > 40 h)**, capacity +1.9 B; **HMS OD +10.26%, SectorMax OD +11.06%** ("acceptable"); DO/ExDO, ROR, OSA, Z-channel Δ; pad life Δ | M | **Speed của Ref không được ghi** (§3.3) |
| D11 W25 | **FP**, H10-GD7S, FPVB, Line 1/2/4 | Program R3: bước 6 170 kg **4/8 → 8/10** | Check qty Ref/Test: L1 117,359 / 264,816; L2 192,130 / 92,792; L4 371,286 / 296,698 pcs | Disk stick upper joban (pad > 40 h): 24% → 14% (Ref period trước đó 6%). OSA defect pad > 40 h giảm ~80/75/55% (L1/L2/L4); Prate/SR Δ; **DO/ExDO Δ**; AOI/SS0 Δ. Một số sub-type **tăng**: L4 Scratch ID 0 → 2.50%; L2 OD damage 0.46 → 0.76% | **H** về n; M về thiết kế (trước/sau) | Khả năng cao là "HOGV1 test 2025, all 3 lines" mà DK7 trích dẫn (§3.4) |
| D12 W25 4M | FP, GD7S tham chiếu HPG1 (V1, Hamai, 650 kg, 22/26 °C) | Bước 7 170 kg giữ 15/8; bước 8 100 kg 0:04: bảng 1 = 8/10, bảng 2 ("New condition") = **4/8** | Như D11 | **Các biểu đồ và số liệu giống hệt D11** (cùng %, cùng check qty) | — | ⚠️ Thay đổi program **khác** D11 nhưng kết quả **trùng** D11 → không dùng D12 làm bằng chứng độc lập. D20 (HPG1) có bước 100 kg = 8/10 → bảng 8/10 trong D12 nhiều khả năng là điều kiện HPG1 (§0); cần người dùng chốt |
| D20/D21 | FP, **HPG1, V1 Hamai** – Ref chuẩn | — (tài liệu điều kiện, không phải test) | — | Program §0. D20/D21 còn có bảng Test 1/2 (4 MC mỗi test; Test 2 = điều kiện V2 15/8 + PC2508C-X3) nhưng **không có kết quả** | — | Baseline của Session 01 |
| D18 W40 *(digest)* | FP, slurry circulation | Tuần hoàn liên tục qua filter 1 µm / 0.1 µm | 1 MC, sau đó 2 MC (filter 0.1 µm) | Prate +8.6% / +2.2% (1 MC), +5.1% (2 MC); SR +8.7 / +1.1 / +5.8%; OSA O; AOI map risky O; **DO/ExDO Δ** | L/M | Thay đổi slurry handling → nằm ngoài "program" (xem §6) |

**Kiểm tra tương đương điều kiện (tóm tắt):**
1. [Fact] 7/13 tài liệu là **PP**: D01–D07. Theo D06 "PP creates edge profile; FP repairs only", và PP–FP ExDO chênh ~25 nm (H10-GD7S V1). ⇒ Hiệu ứng ở PP **không chuyển thẳng** sang FP.
2. [Fact] Hướng của slurry life **ngược nhau** giữa PP và FP:
   - PP (D06): ski-jump ở **đầu** slurry life.
   - FP (`02` §3.2, HPG1): ExDO giảm, tức ski-jump, ở **cuối** slurry life (sau slurry #20).
   - ⇒ Cơ chế "sub step sửa ski-jump đầu slurry life" của PP **không** tự động giải thích FP. [Hypothesis]
3. [Fact] Trong D01, D03, D05 có **item/lot code Ref ≠ Test**, và Ref không ghi số lượng → Ref có thể là dữ liệu sản xuất cùng hoặc khác kỳ. Đây là nguồn confounding.
4. [Fact] Item khác nhau giữa các nguồn:
   - HPG1: D01, D03–D05, `02`.
   - H10-GD7S: D02, D06–D11, DK11–19.
   - HLAO background dùng H10-GG597B (DK2–3).
5. [Fact] MC type: các report đọc được đều ghi Hamai (D06, D12). Fuso chỉ xuất hiện trong bảng factor ("Fuso tốt hơn Hamai" ở D06, D08) → **chưa có test program nào trên Fuso**.
6. [Fact] Phần lớn kết quả chỉ được đánh giá bằng ký hiệu O/Δ/X, không có p-value/CI. Ngoại lệ có n lớn: D11 (≥ 90k pcs/nhóm) và DK11–19 (Minitab, N ExDO 1,295/408).

---

## 2. Bảng trade-off Program ↔ ExDO/DO ↔ Prate/capacity ↔ OD rough/OSA (chỉ số liệu HOYA)

Ký hiệu: ↑/↓ = thay đổi so với Ref của báo cáo đó; O/Δ/X/◊ như báo cáo; "—" = báo cáo không ghi.

| Đòn bẩy program | Nguồn (process, tin cậy) | ExDO / DO | Prate / SR / P-time | Capacity | OD rough (HMS/SectorMax OD) | OSA / scratch | Khác |
|---|---|---|---|---|---|---|---|
| **Weight ↑** 600 → 650 kg | D02, D07b (PP; M, L) | PP ExDO Std xấu hơn; **FP ExDO NG USL & LSL ↑** (D02); FP DO/ExDO std xấu hơn (D07b) | Prate +5% | +1.7 B / ~+1 B | — | Scuff 1P ↑ (D02) | — |
| **Weight ↓** 650 → 600 kg, slurry #1 | `02` §3.6 (FP HPG1, 10 MC; M) | ExDO Cpk 0.52 → 0.63, NG USL 7.13 → 4.93% | SR −6.6/−7.6%, PR −6.7/−7.6% | — | — | AOI, OSA, NRD Δ | Ra/Rq Test cao hơn |
| Weight ↓ 650 → 330 kg | D08 *(digest)* (FP; ?) | — | — | — | no tendency | — | — |
| Weight ↓ + time bù (SR = Ref) | `02` §3.4 (FP HPG1, 1 MC; L) | ExDO **= Ref** | SR giữ | — | — | — | Cơ sở cho "ExDO đi theo FPSR" |
| **Time ↓** 4.5 → 3.5 min | `02` §3.4 (FP HPG1, 2 MC; L) | ExDO tốt | SR ↓ | ↑ | — | không loại hết defect | **HMS Wq xấu** |
| **Sub step: có vs không** | D01 sim, D05 sim 2, D06 (PP; L); DK6 (?, §3.4) | Ski-jump/variation **tốt hơn** khi có sub step (4/4 nguồn) | PP Prate −5~7% (D06) | −2 / −1.3 B (D06, PP) | — | — | — |
| Sub step: **thời lượng** | D01 test, D05 sim 2 (PP; L) | Ngắn hơn → variation xấu hơn tại slurry life đó; dài hơn → tốt hơn ở cuối slurry life (D01). 1–4 min: không xu hướng rõ (D05) | PR/time/SR "↓3%, ↓10%, ↓5%" (D01, không rõ đại lượng) | −0.15 B ước tính (D01) | — | — | — |
| Multi-step (main/sub lặp) | D05 (PP, 1 MC × 15 B; L) | PP & FP ski-jump O; Dub off O | **Prate −4~9%, P-time +1.3–1.5 min** | ↓ (không ghi số) | — | PPVI Δ | — |
| Sub step 450 kg + smooth end step + 15/9 + P-time −1' (**Cond 4**) | DK11–19 (FP GD7S, 3 MC, trước/sau; M) | ExDO Std 21.03 → 17.64, NG 21.3 → 13.5%; Dub off Std 7.50 → 6.29 | SR 0.902 → 0.865 (−4.1%); **PR 0.197 → 0.171 (−13.2%)** | 72.3 → 74.3 (Man/MC 2.39 → 2.35; Cond 3 → 4 phần lớn nhờ Man/MC + P-time) | HMS Wq/SectorMax (toàn đĩa) ↑ nhẹ; **SectorMax OD chưa báo cáo** | OSA ~1.1 → 0%; Z-channel ~4.9 → 2.9% | MW/NW ↑ nhẹ; SS0 ↓ |
| A + B + Revo/Rota 3/−3 (Cond 1–2) | DK10, DK24 (FP; L) | DO/ExDO variation tốt hơn | **PR −13.1%** | Not OK | — | — | NW, HMS Wq tốt hơn |
| **Speed upper ↓** 15/11 → 15/8 | D08, D09 (FP; M) | DO/ExDO Δ | Prate −8.15% / −8.77~9% | −3 B (toàn pad life) / −1 B (pad > 40 h) | **SectorMax OD −27%**, OD rough NG 5.4 → 0% | Δ (D09) | Disk stick joban upper ↑ (D11 background) |
| Speed 10/6 | D08 (FP; L) | Δ | Prate X | ↓ | HMS/SectorMax OD O | — | — |
| **Speed 2-step** (15/11 → 15/8) | D09 sim (vs 15/11), D10 mass (vs Ref 1 step) | Δ | D09: Prate Δ vs 15/11. D10: SR +4.52%, Prate +13.91% | **+1.9 B** (D10) | D09: O 20–25% vs 15/11. D10: **+10~11% vs Ref** | Δ | — |
| **End step speed** 170 kg 4/8 → 8/10 | D11 (FP, 3 line, n lớn; H/M) | **Δ** | Δ | — | HMS/SectorMax OD Δ | OSA pad > 40 h −55~80%; disk stick 24 → 14%; một số sub-type ↑ | AOI/SS0 Δ |
| Revo/Rota 4/−4 → 4/4 | D03, D04 (PP; L) | Lần 1 O, lần 2 Δ | Δ | — | — | PPVI Δ | — |
| Circulation liên tục (filter 0.1 µm) | D18 *(digest)* (FP; L/M) | Δ | Prate +5.1~8.6%, SR +5.8~8.7% | (↑ tiềm năng, chưa tính) | — | OSA O, AOI map risky O | NW O |
| Cooling In→Out + 24 °C (PP VA) | D07a *(digest)* (PP, 5 MC; M) | Δ | Prate +8~9% | +1.8/+2.7 B | — | — | Parallel/TN diff +8~17% |

**Đọc bảng (chỉ mô tả, không kết luận nhân quả):**
- [Fact] Trong dữ liệu HOYA, mọi đòn bẩy cải thiện **edge** bằng program đều đi kèm **giảm Prate/SR hoặc tăng P-time**:
  - weight ↓;
  - time ↓ (còn làm HMS Wq xấu);
  - sub step / multi-step: Prate −4~9%;
  - Cond 4: PR −13.2%.
  
  Các đòn bẩy **tăng** Prate ít nhất một lần đi kèm edge xấu đi hoặc OD rough tăng:
  - weight ↑ → FP ExDO NG ↑;
  - 2-step → SectorMax OD ↑ so với Ref của D10.
- [Fact] Các đòn bẩy cho **defect/OD rough** (end step speed, upper speed ↓, 2-step) đều có **DO/ExDO Δ**. Trong dữ liệu hiện có, nhóm "edge" và nhóm "defect" **không xung đột** trên edge.
- [Fact] Hai đòn bẩy tăng Prate **mà DO/ExDO Δ** đều **nằm ngoài program**: D18 (circulation) và D07a (cooling). Đây là điểm nối với Session 02 / Common (§6).
- [Hypothesis] Ngoại suy từ hai điểm trên: nếu edge của FP đi theo FPSR (`02`), thì "không gian tự do" để cải thiện edge **mà không mất capacity** chủ yếu nằm ở các đòn bẩy tăng PR mà không đổi shape (slurry handling, nhiệt độ), dùng để bù cho các bước program làm giảm PR.

---

## 3. Đánh giá các mâu thuẫn

### 3.1 W19 (D03) vs W20 (D04): Revo/Rota 4/4
| Hạng mục | Nội dung |
|---|---|
| Dữ kiện [Fact] | Cùng thiết kế, cùng 4/4, mỗi lần **1 pad life**. Lần 1: PP/FP ExDO **O**. Lần 2: **Δ**. Ref ghi "---", item code Ref (GO597B-DG) ≠ Test (DG97O5H07). Test 4/−2 và 2/−4 (@17/13) chỉ có hình orbit, kết quả "Wait" (chưa báo cáo) |
| Đánh giá | Không phải hai kết quả trái ngược trên cùng dữ liệu, mà là **không lặp lại được** (irreproducibility). Với n = 1 pad life/lần và Ref không cùng kỳ, chênh lệch giữa hai pad life (pad lot, slurry lot, incoming) có thể lớn bằng hoặc hơn hiệu ứng 4/4 [Hypothesis]. D06 cũng ghi "Rev/Rot: not clear" |
| Kết luận Session 01 | Hiệu ứng Revo/Rota lên ExDO **chưa xác định**. Dữ liệu PP 4/±4 **không áp dụng** cho FP (2/−3, máy/program khác). Ở FP, Revo/Rota mới chỉ thay đổi trong Cond 1–3 (3/−3), và ở đó bị gộp với A + B → cũng không tách được |
| Cần | Raw data W19/W20 (ExDO theo batch, pad ID) để ước lượng σ giữa các pad life; kết quả 4/−2 và 2/−4 nếu đã chạy |

### 3.2 W12 (D01) "sub step theo slurry life không cải thiện" vs W49 (D05/D06) "sub step cải thiện ski-jump"
| Câu hỏi | D01 W12 | D05 W49 RS-P | D06 W49 PP H10 |
|---|---|---|---|
| So sánh gì | Ref **đã có** sub step 2 min vs **phân bổ lại** 1/2/4 min, tổng gần bằng | Không có sub step vs có sub step (sim); single vs multi-step | Sub step chỉ slu 1 vs **mở rộng** sub step sang slu 1–5 |
| Response | Variation ExDO **gộp** mọi slurry life | Giá trị **ski-jump** | Ski-jump, NG LSL |
| Kết quả [Fact] | Gộp: không cải thiện. Theo slurry life: **xấu hơn** khi giảm còn 1 min, **tốt hơn** khi tăng lên 4 min | Có sub step: tốt hơn rõ. 1→4 min: không xu hướng rõ | Tốt hơn, không FP NG LSL |

- **Đánh giá:** hai nguồn **không mâu thuẫn**. Chúng trả lời hai câu hỏi khác nhau:
  1. *Có sub step hay không* → 4/4 nguồn cùng chiều có lợi: D01 sim, D05 sim 2, D06, DK6. [Fact, mỗi nguồn L]
  2. *Thời lượng sub step* → bằng chứng **không nhất quán**: D01 cho thấy hiệu ứng cục bộ theo slurry life, D05 sim 1–4 min không rõ xu hướng. [Fact] Một cách giải thích khả dĩ là hiệu ứng bão hòa ở khoảng thời lượng đã có, và D01 "không cải thiện" vì phần xấu đi ở slu 1–5 bù trừ phần tốt lên ở slu 10–12. [Hypothesis]
- **Hệ quả cho FP Cond 4:** dữ liệu ủng hộ việc **có** sub step, không ủng hộ một **thời lượng tối ưu** cụ thể. Tất cả bằng chứng thời lượng đều ở **PP**.

### 3.3 W51 (D10) 2-step "SectorMax OD +11%" vs W15 (D09) 2-step "SectorMax OD O 20–25%"
| Hạng mục | D09 W15 | D10 W51 |
|---|---|---|
| Ref | **15/11, 6 min** (ghi rõ) | "Ref 1 step, 7 min" (**speed không ghi**) |
| Test | 15/11 4' → 15/8 2' (6 min) | 2-step, 6.5 min |
| Cỡ mẫu | Sim 1 MC, pad > 70 h, 2 batch/điều kiện; bảng kết quả không ghi n | Mass test; n không ghi |
| Prate | Δ vs 15/11; tốt hơn 15/8 8.77% | **+13.91% (pad > 40 h)** |
| SectorMax OD | O 20–25% vs 15/11; "tăng khi giảm thời gian low speed" | **+11.06%** vs Ref |

- **Đánh giá [Hypothesis, độ tin cậy khá – được củng cố bởi D20]:** hai kết quả **nhất quán** nếu Ref của D10 là điều kiện mass lúc đó, tức **15/8 cho pad > 40 h**. Theo D09, điều kiện này đã áp dụng mass trước D10. D20 (Ref HPG1) cũng chính là dạng tách theo pad life này: 15/11 khi < 40 h, 15/8 khi > 40 h (người dùng xác nhận).
  - Khi đó thứ tự SectorMax OD là: **15/8 (thấp nhất) < 2-step < 15/11**.
  - Thứ tự này khớp với chính quan sát của D09: "SectorMax OD tăng khi giảm thời gian low speed".
  - Prate +13.91% "từ pad life > 40 h" cũng phù hợp với việc so 2-step với 15/8. Theo D09, 15/8 có Prate thấp hơn 15/11 khoảng 8.8–9%.
- **Còn mở:** cần xác nhận speed/pad-life split của Ref D10 [EV: tra program].
- **Hệ quả:** 2-step là điểm trade-off **trung gian** (capacity ↑, OD rough ↑ so với 15/8). Đây không phải mâu thuẫn.

### 3.4 Phát hiện thêm: nguồn bằng chứng lịch sử của deck v20
| Claim trong deck | Nguồn có khả năng [Hypothesis, dựa trên ngày/mô tả trùng khớp] | Hệ quả |
|---|---|---|
| DK6 "History test: sub step lowers Std & NG… Mechanism = hypothesis (V1 PE report, 4-Dec-2024)", GG597B-L1P | **D06** (V1 PE, 4/Dec/2024, "H10 – Zero sky-jump"). Đây là **sub step ở PP** (slu 1–5, Hamai, 40 pcs). Hình cơ chế "low weight → edge pressure ≈ surface" ở DK6 trùng D06 trang 10 | Bằng chứng cho **A (sub step tại FP)** có thể chủ yếu đến từ **PP**. Các số DK6 (ExDO NG 43.82% → 10.49%, Dub off Std 10.72 → 6.80) **không có trong text của D06** → cần nguồn gốc của các con số này |
| DK7 "HOGV1 test (2025): gradual end step lowers OSA defect in all 3 lines" | **D11** (FPVB, Jun-2025, Line 1/2/4: OSA pad > 40 h −80/75/55%) | Thay đổi ở D11 chỉ là **1 bước** (170 kg 4/8 → 8/10). Profile Cond 4 khác hẳn: 450 → 300 → 100 kg; 15/9 → 10/4 → 8/10 → 4/5 |

[Fact] Trong Cond 4 (DK9), **upper speed không giảm đơn điệu**: 9 → **4** → **10** → 5 rpm. Lower thì giảm đơn điệu: 15 → 10 → 8 → 4. Cơ chế D11 nêu là "giảm tốc **đột ngột** → ma sát cục bộ". Vì vậy "smooth end step" của Cond 4 chỉ "smooth" theo lower platen. [Hypothesis: bước upper 9 → 4 ở 300 kg có thể là một transient mới; cần dữ liệu Z-channel theo step/side để đánh giá]

### 3.5 Quy tắc "Lower − Upper = 2 × Revo" (D03 định nghĩa) – phát hiện phụ
[Fact] D03/D04 định nghĩa:
- "Speed: Lower – Upper = 2 Revo";
- "Revo: rotational speed of carrier relative to sun gear";
- "Rota: absolute rotational speed of carrier".

Đối chiếu các điều kiện có trong tài liệu:

| Điều kiện | L − U | 2 × Revo | Thỏa? | Nguồn |
|---|---|---|---|---|
| PP 19/11, Revo 4 | 8 | 8 | ✓ | D02, D03 |
| PP 17/13, Revo 2 | 4 | 4 | ✓ | D03 Test 3 |
| FP 15/11, Revo 2 | 4 | 4 | ✓ | D08, D09, `01` |
| FP 10/6, Revo 2 | 4 | 4 | ✓ | D08 Test 2 |
| FP Cond 1–3 15/9, Revo 3 | 6 | 6 | ✓ | DK8 |
| **Ref HPG1 D20, pad < 40 h: 15/11, Revo 2** | 4 | 4 | ✓ | D20 |
| **Ref HPG1 D20, pad > 40 h: 15/8, Revo 2** | 7 | 4 | ✗ | D20, D09, D11, DK9 |
| **FP Cond 4 15/9, Revo 2** | 6 | 4 | ✗ | DK8 |

- [Fact] Các điều kiện được *thiết kế* trong test (D03, D08 Test 2, Cond 1–3) đều thỏa quy tắc. Các điều kiện **không** thỏa là:
  - 15/8 (giảm upper để trị OD rough). Đây là **một phần của chính Ref HPG1 D20** khi pad > 40 h.
  - **Cond 4** (giữ 15/9 nhưng đưa Revo về 2).
- **Không coi việc không thỏa quy tắc là lỗi.** Ref chuẩn D20 đang chạy 15/8 với Revo 2 trong sản xuất. D09 cho thấy điều kiện này đạt OD rough NG 0% và DO/ExDO Δ. Nguồn gốc của "quy tắc" (yêu cầu của maker, quy ước thiết kế, hay chỉ là mô tả) chưa rõ.
- [Hypothesis] Nếu upper quay ngược chiều lower và Revo là tốc độ quay quanh tâm của carrier, thì quy tắc tương đương với **vận tốc tương đối carrier–platen bằng nhau ở mặt trên và mặt dưới**:
  - 15/11: |15 − 2| = |−11 − 2| = 13 → cân bằng.
  - 15/8: 13 vs 10.
  - 15/9: 13 vs 11.
  
  Khi đó vi phạm quy tắc có thể làm **removal/edge hai mặt (side A/B) lệch nhau**. Điều này phù hợp về hướng với D09: OD rough "main Top side", cải thiện bằng cách giảm upper speed. **Chiều quay và định nghĩa Revo cần maker/maintenance xác nhận**; đây chỉ là giả thuyết kinematics.
- Kiểm chứng được **offline** bằng ExDO side A vs B sẵn có (§4, idea P1-3).

---

## 4. Research ideas

> Không đưa mức thông số mới. Các thiết kế chỉ dùng các program **đã chạy** (Ref R1/R2, Cond 1–4, R3/D11, D09 2-step), và chỉ triển khai sau khi chốt Ref program và safe limits. Ưu tiên: **P1** = làm ngay, không tốn giờ máy; **P2** = test máy với mức đã chạy; **P3** = cần thêm thông tin hoặc safe limits.

### P1-1 · Mediation: Cond 4 cải thiện ExDO qua FPSR hay qua "edge repair"? — **Data-backed**
| Mục | Nội dung |
|---|---|
| Background | Cond 4: ExDO NG 21.3 → 13.5% **và** SR 0.902 → 0.865 µm (DK11, DK15). `02`: trong 600–650 kg, ExDO đi theo FPSR (1 MC) |
| Mechanism | (1) Removal ít hơn → ít roll-off. (2) Weight thấp ở cuối chu kỳ → áp lực mép ≈ bề mặt (D06, PP) |
| Hypothesis | Sau khi điều chỉnh theo SR, hiệu ứng condition lên ExDO còn khác 0 → có hiệu ứng "shape" riêng |
| Design | Offline trên data W49 Minitab (per disk/batch): mixed model `ExDO ~ condition + SR + slurry_life + pad_life + side + (1|MC)`; mediation (condition → SR → ExDO); phân tích riêng tail USL và tail LSL |
| IV / DV | IV: condition, SR, slurry life, pad life, MC, side. DV: ExDO, NG USL, NG LSL, Dub off |
| Expected | Hai khả năng, chưa biết khả năng nào: (a) phần lớn hiệu ứng đi qua SR → điều khiển FPSR là đủ; (b) còn hiệu ứng trực tiếp → sub step có giá trị riêng |
| Benefit | Quyết định hướng tối ưu (FPSR schedule hay program shape) mà không tốn giờ máy |
| Risk | Ref và Cond 4 khác kỳ → confounding thời gian; SR đo theo batch chứ không theo disk |
| Priority | **P1** |

### P1-2 · SectorMax OD / OD rough của Cond 4 theo pad life — **Data-backed**
| Mục | Nội dung |
|---|---|
| Background | Mass đang dùng 15/8 cho pad > 40 h vì OD rough (D09: NG 5.4 → 0%). Cond 4 dùng **15/9** (DK8, không ghi phân theo pad life). DK17 chỉ báo cáo HMS Wq/SectorMax toàn đĩa (↑ nhẹ) |
| Mechanism | Upper speed ↑ → rung ở OD/Top side (giả thuyết của D08/D09) |
| Hypothesis | Ở pad > 40 h, Cond 4 có SectorMax OD/HMS OD cao hơn Ref |
| Design | Offline: tách HMS OD/SectorMax OD và OD rough NG của Cond 4 vs Ref theo bin pad life (≤ 40 / > 40 / > 50 / > 70 h) và theo side |
| IV / DV | IV: condition × pad-life bin. DV: SectorMax OD, HMS OD, OD rough NG |
| Expected | Biết Cond 4 có tái tạo rủi ro OD rough hay không trước khi mở rộng 1 line |
| Benefit | Chặn rủi ro khách hàng (OD cluster, D09/D10) khi expand |
| Risk | Pad > 40 h trong 3 MC có thể ít mẫu |
| Priority | **P1** (trước W51–W52 expand) |

### P1-3 · Kiểm tra quy tắc "L − U = 2 Revo" với dữ liệu side A/B — **Hypothesis**
| Mục | Nội dung |
|---|---|
| Background | §3.5. 15/8 và Cond 4 vi phạm quy tắc; OD rough tập trung Top side (D09) |
| Mechanism | Vận tốc tương đối carrier–platen trên/dưới không cân bằng → removal và edge hai mặt lệch nhau [Hypothesis, cần xác nhận chiều quay] |
| Hypothesis | Chênh lệch ExDO (side A − side B) lớn hơn ở các điều kiện vi phạm quy tắc |
| Design | Offline: Δ_side = ExDO_A − ExDO_B, paired theo disk.<br>(1) **Trong chính Ref HPG1 D20**: pad < 40 h (15/11, thỏa quy tắc) vs > 40 h (15/8, không thỏa). Đây là "thí nghiệm tự nhiên" nhưng **bị confounded với pad life** → so thêm ngay quanh ranh giới 40 h, hoặc dùng pad-life làm covariate liên tục.<br>(2) Cond 1–3 vs Cond 4 (deck, GD7S, cùng 3 MC).<br>Song song, hỏi maker/maintenance về chiều quay và định nghĩa Revo/Rota |
| IV / DV | IV: (L − U − 2·Revo), pad life. DV: Δ_side ExDO, Δ_side Dub off, OD rough theo side |
| Expected | Có/không có tín hiệu bất đối xứng. Nếu có → thêm "cân bằng hai mặt" vào tiêu chí thiết kế program |
| Benefit | Giải thích một phần NG một phía; định hướng chọn Revo khi đổi speed |
| Risk | Side A/B có thể không map trực tiếp sang upper/lower (phụ thuộc cách lật disk khi đo) → cần xác nhận quy ước |
| Priority | **P1** (offline) |

### P2-1 · Tách A (sub step) và B (smooth end step) bằng các mức đã chạy — **Data-backed (thiết kế)**
| Mục | Nội dung |
|---|---|
| Background | A và B luôn đi cùng nhau trong Cond 1–4 (DK5). Bằng chứng riêng của A đến từ PP (D06), của B đến từ một thay đổi 1 bước (D11) |
| Mechanism | A: áp lực mép ở cuối chu kỳ. B: transient ma sát khi đổi step |
| Hypothesis | A chủ yếu tác động edge (ExDO/Dub off); B chủ yếu tác động OSA/Z-channel; tương tác A × B nhỏ |
| Design | 2 × 2 factorial, level = khối step **đã chạy**: A0 = phần sau main của Ref, A1 = sub step Cond 4; B0 = end step của Ref, B1 = end step của Cond 4. Các phần còn lại cố định. Chạy **song song nhiều MC**, block theo MC và pad-life window (**< 40 h / > 40 h**, vì speed Ref khác nhau), cùng cửa sổ slurry life. Cỡ mẫu tính từ σ của P1-1.<br>**Phải chọn item trước:** với GD7S, Ref = R1 (A0/B0 lấy từ R1). Với HPG1, Ref = D20 (A0 = M32 650 kg 2:00 + M09 170 kg; B0 = code 11 100 kg 8/10), nhưng Cond 4 **chưa từng chạy trên HPG1** → cần safe check trước |
| IV / DV | IV: A, B. DV: ExDO A/B, Dub off, Z-channel, OSA, SR, PR, SectorMax OD |
| Expected | Ước lượng hiệu ứng riêng của A và B có CI |
| Benefit | Giữ lại phần có giá trị, bỏ phần gây mất PR (Cond 4 PR −13.2%) |
| Risk | **Phụ thuộc chốt Ref (R1/R2)**; tổ hợp A0B1/A1B0 chưa từng chạy dưới dạng program hoàn chỉnh → cần maintenance xác nhận chuyển step an toàn; mất capacity khi chạy test |
| Priority | **P2** (sau P1-1 và chốt Ref) |

### P2-2 · Mức độ "smooth" của end step: upper speed đơn điệu — **New idea**
| Mục | Nội dung |
|---|---|
| Background | Cond 4: upper 9 → 4 → 10 → 5 (không đơn điệu). D11: bỏ một bước giảm đột ngột → OSA giảm mạnh; nhưng L4 Scratch ID ↑, L2 OD damage ↑ |
| Mechanism | Transient ma sát/lực ở **mỗi** lần đổi speed hoặc weight, ở cả hai platen [Hypothesis] |
| Hypothesis | Z-channel/OSA còn lại trong Cond 4 (~2.9%) liên quan đến bước upper 9 → 4 ở 300 kg |
| Design | Bước 1 (offline): phân loại Z-channel/OSA sub-type theo side (Top/Bottom) và vị trí (OD/ID) cho Cond 4 vs Ref. Bước 2 chỉ làm nếu bước 1 có tín hiệu **và** có safe limits: biến thể end step dùng các cặp speed đã chạy (vd 8/10, 4/5) |
| IV / DV | IV: profile end step. DV: Z-channel theo sub-type/side, OSA, disk stick, ExDO |
| Expected | Biết defect còn lại có gắn với transient của upper hay không |
| Benefit | Giảm Z-channel (loss lớn nhất ở HLAO: 4–7%/ngày, DK3) |
| Risk | Thay đổi profile có thể ảnh hưởng ExDO (Cond 4 đổi đồng thời); mức mới phải qua safe limits |
| Priority | Bước 1 **P1**; bước 2 **P3** |

### P2-3 · Kết hợp 2-step speed với Cond 4 cho pad > 40 h — **Data-backed / Hypothesis**
| Mục | Nội dung |
|---|---|
| Background | D10: 2-step +1.9 B, SectorMax OD +11% vs 15/8. Cond 4 mất PR 13.2% nhưng giữ capacity nhờ Man/MC (DK21) |
| Mechanism | Speed cao ở đầu chu kỳ → PR ↑; speed thấp ở cuối → hạn chế OD rough. DO/ExDO Δ (D09, D10) |
| Hypothesis | Main step 2-step có thể bù PR cho Cond 4 mà không làm xấu ExDO; nhưng OD rough ↑ so với 15/8 |
| Design | Chỉ sau P1-2. Ghép main step 2-step **đã chạy** (D10) với phần sub/end step của Cond 4; so sánh với Cond 4, block theo pad life |
| IV / DV | IV: main step (Cond 4 vs 2-step). DV: PR, SR, ExDO, SectorMax OD, HMS OD, Z-channel |
| Expected | Đánh đổi định lượng giữa capacity và OD rough |
| Benefit | Dự phòng capacity khi Man/MC không giữ được |
| Risk | 2-step và Cond 4 chưa từng chạy cùng nhau; SR ↑ → ExDO ↑ (theo FPSR) → có thể làm mất lợi ích A |
| Priority | **P3** |

### P3-1 · Sub step theo slurry life tại FP — **Hypothesis**
- Background: D01 (PP) cho thấy hiệu ứng thời lượng sub step mang tính cục bộ theo slurry life. FP ski-jump ở **cuối** slurry life (`02`), ngược với PP.
- Hypothesis: tăng phần sub step (hoặc giảm FPSR) ở cuối slurry life tại FP sẽ giảm ski-jump. Chiều này khác PP, nên không dùng lại thiết kế D01.
- Design: offline trước — ExDO theo slurry life của Cond 4 (DK12 có điểm thấp ở slurry #25, ít disk). Chỉ thiết kế test sau khi có kết quả P1-1.
- Risk: capacity; PR giảm theo slurry life (`01` §2.3) đã được bù bằng time.
- Priority: **P3**.

### P3-2 · Revo/Rota tại FP — **Hypothesis**
- Background: PP 4/4 không lặp lại được (§3.1). FP 3/−3 bị gộp với A + B (Cond 1–2, PR −13.1%).
- Design: (1) offline mô phỏng orbit/v_rel theo `B` §B1.3 (cần kích thước máy); (2) re-analysis raw W19/W20 có block theo pad life. **Không test máy** trước khi có σ giữa các pad life.
- Priority: **P3**.

### P3-3 · Multi-step (main/sub lặp) tại FP — **New idea** (chỉ ghi nhận)
- D05 (PP): ski-jump O, nhưng Prate −4~9%, P-time +1.3–1.5 min.
- Ở FP, capacity là ràng buộc chính và cơ chế PP ≠ FP (§1).
- Chưa có cơ sở ưu tiên. **P3.**

---

## 5. Tóm tắt điểm cần người dùng xác nhận (bổ sung cho `S2` §3.1)
1. ~~Ref program~~ → đã chốt: **D20 (HPG1)**. Còn mở:
   - ~~Session 2 tối ưu cho HPG1 hay H10-GD7S HLAO?~~ → **Người dùng chốt (2026-12-17): HPG1, Ref D20.**
     - Deck v20 (GD7S, Ref R1) và D06–D11 (GD7S) chỉ được dùng làm bằng chứng tham khảo **khác item**.
     - P2-1 thiết kế theo nhánh HPG1, với A0/B0 lấy từ D20.
     - Cond 4 chưa từng chạy trên HPG1 → cần safe check trước.
   - HLAO thuộc V1 hay V2?
   - Ranh giới đúng tại 40 h.
2. Nguồn số liệu DK6 (ExDO NG 43.82% → 10.49%, Dub off Std 10.72 → 6.80, GG597B-L1P): test **FP** sub step hay **PP** sub step (D06) đo tại FP?
3. D12: chiều thay đổi bước 8 (8/10 → 4/8 hay ngược lại), và vì sao kết quả trùng D11.
4. D10: speed và pad-life split của "Ref 1 step 7 min".
5. Chiều quay upper/lower, định nghĩa Revo/Rota trên máy FP (Hamai), và quy ước side A/B ↔ upper/lower khi đo Microxam.
6. Cond 4 có tách speed theo pad life (15/9 cho mọi pad life?) không.
7. Raw data: W49 Minitab (Cond 4 vs Ref), W19/W20, W25 (theo side, sub-type).

---

## 6. Cross-topic requests cho Session 02 (Master chuyển)
| # | Request | Lý do từ phía FP Program |
|---|---|---|
| X1 | Đánh giá D18 (circulation liên tục, filter 0.1 µm) về cơ chế slurry (PSD, kết tụ khi ngừng bơm) và xác nhận nó **không** thay đổi chemistry | D18: Prate +5.1~8.6%, DO/ExDO Δ, OSA O. Đây là đòn bẩy tăng PR "không đổi shape" duy nhất trong dữ liệu FP. Nếu áp dụng, **bảng time theo slurry life phải chỉnh lại** để giữ FPSR. *Master đã phân loại: D18 = Common. Session 02 phụ trách cơ chế slurry, Session 01 phụ trách hệ quả lên edge/FPSR (xem §8)* |
| X2 | Dữ liệu slurry aging theo slurry life (PSD, ion, pH drift) làm covariate | FP ski-jump cuối slurry life; sub step/FPSR schedule theo slurry life (P3-1) cần biết PR suy giảm do slurry hay do pad |
| X3 | Thống nhất **taxonomy defect**: OSA defect, Z-channel (scratch 1/2, shallow), AOI map risky (micro pit/tiny scratch – D13, D18), OD rough | Program (transient ma sát) và slurry (hạt cứng/kết tụ) đều được viện dẫn cho "scratch". Cần tách sub-type để không quy hai cơ chế cho cùng một defect |
| X4 | HPG1 vs GD7S: giả thuyết Ba/Ca/Mg (`02`) chỉ cho HPG1; deck v20 và D06–D11 là GD7S | Tránh dùng cơ chế slurry của HPG1 để giải thích ExDO GD7S |

---

## 7. Next actions – Session 01
1. Chờ người dùng/Master trả lời §5 (đặc biệt: item mục tiêu HPG1 hay GD7S; nguồn số DK6; raw data).
2. Khi có raw data: chạy P1-1, P1-2, P1-3 (offline), cập nhật bảng trade-off với CI.
3. Chỉ sau đó mới thiết kế chi tiết P2-1 (cỡ mẫu, MC, block).

---

## 8. Response to Session 02 (cross-topic từ `S02_Round1_Additive.md`, qua Master)

### (a) D18: SR +5.8–8.7% nhưng DO/ExDO Δ – có mâu thuẫn với mô hình "ExDO theo FPSR" không?
**Kết luận: không phải bằng chứng chống lại. Dữ liệu D18 không đủ độ nhạy để thấy hiệu ứng mà mô hình dự đoán.**
- [Fact] D18 *(digest)* chỉ có 1 MC (rồi 2 MC), được đánh giá bằng ký hiệu Δ, **không ghi SR tuyệt đối** → không biết SR có vượt 0.85 µm hay không.
- [Fact] Độ lớn hiệu ứng mà dữ liệu HOYA cho thấy:
  - Giảm weight 650 → 600 kg (HPG1, 10 MC, `02` §3.6): SR −6.6~7.6% đi kèm ExDO ave −1.9 nm (24.08 → 22.15).
  - Std ExDO của quá trình là 9.5–10.1 nm.
- [Hypothesis] Nếu hệ số tương tự áp dụng, SR +6–9% tương ứng với ExDO thay đổi cỡ +2 nm. Với 1–2 MC, mức này **nằm trong nhiễu** và sẽ hiện ra là "Δ". ⇒ "Δ" ở D18 **phù hợp với cả hai khả năng**: có hiệu ứng nhỏ hoặc không có hiệu ứng.
- [Fact] Cửa sổ W37 (0.70–0.85 µm) là phi tuyến: ExDO "tăng mạnh" > 0.85 µm (`02` §3.5). Vì vậy rủi ro thực tế phụ thuộc SR nền:
  - Ở slurry #1, SR đang cao hơn target 14.9% (`02`). +6–9% có thể đẩy SR ra xa hơn khỏi cửa sổ.
  - Ở cuối slurry life (SR thấp), cùng mức tăng có thể **kéo SR về lại** cửa sổ.
- **Cần:** SR tuyệt đối theo slurry life của D18 (Ref/Test), ExDO A/B theo batch → so sánh trong cùng bin SR.

### (b) Logic bù để giữ FPSR khi slurry treatment làm PR tăng 5–11%
Chỉ nêu hướng/logic, không đưa số:
1. **Biến điều khiển nên là P-time theo slurry life, không phải weight.**
   - [Fact] Bảng P-time theo slurry life đã là cơ chế bù sẵn có (D20: 6–8 min theo 6 bin slurry life).
   - [Fact] Weight thay đổi cả shape. Weight ↑ đi kèm FP ExDO NG ↑ (D02); weight ↓ + time bù cho ExDO = Ref (`02`, 1 MC).
   - ⇒ Giữ weight = Ref, chỉ chỉnh phần thời gian biến thiên (code 50).
2. **Chỉ chỉnh phần biến thiên.** Các bước cố định (code 00 0:10, code 32 2:00 @ 650 kg, code 09 0:10 @ 170 kg) cũng tạo removal. Thời gian code 50 mới cho mỗi bin slurry life được tính từ: SR target trừ phần removal của các bước cố định, chia cho PR đo được của bin đó dưới điều kiện treatment.
3. **PR phải đo theo từng bin slurry life**, không dùng một % chung. Lý do: PR suy giảm theo slurry life (`01` §2.3), và treatment có thể làm **thay đổi độ dốc** suy giảm, không chỉ mức trung bình (D18 nhắm đúng vào cơ chế suy giảm theo slurry life).
4. **Ràng buộc:**
   - Không đi dưới P-time thấp nhất đã chạy an toàn cho item đó. [Fact] `02`: 3.5 min → HMS Wq xấu.
   - Kiểm tra HMS Wq, SectorMax OD và OD rough theo pad life (< 40 / > 40 h), vì speed Ref khác nhau.
   - SR phải nằm trong cửa sổ ở **mọi** bin slurry life, không chỉ trung bình.
5. **Lợi ích capacity** = thời gian code 50 tiết kiệm được. Không tính trước khi có PR đo thực.

### (c) Nhiệt độ ↔ edge/ExDO: dữ liệu HOYA hiện có
| Nguồn | Nội dung [Fact] | Liên quan edge |
|---|---|---|
| `02` §3.4 | Cooling 5 → 7.5 L/min (slurry 21–30): **không tương quan** với ExDO | Trực tiếp, nhưng cooling flow ≠ nhiệt độ slurry |
| D07a *(digest)* | PP VA: cooling In→Out + full contact 24 °C → Prate +8~9%, **DO/ExDO Δ**, parallel/TN diff +8~17% | PP, không phải FP |
| `01` §2.4 | Dressing new pad theo vùng dùng nhiệt độ RO 17–28 °C để điều khiển vùng cắt (thermal deformation của plate); "NG Flatness, Ex Dub off" xử lý bằng dressing | Gián tiếp: nhiệt độ plate → profile pad → edge |
| D20 | Spec: full contact 22 °C; trước dressing 23.0 ± 0.5; trước polishing slurry #1 23.5 ± 0.5; sau polishing ≥ 22.0 °C; inlet joban & slurry tank 17.0 °C | Spec, không có dữ liệu edge theo nhiệt độ |
| D13 *(digest)* | Ultrasonic: slurry 25 / 25 / 27 / 31 °C; mức 9 → slurry khô | Không đo edge theo nhiệt độ |

- **Không tìm thấy dữ liệu HOYA nào liên kết trực tiếp nhiệt độ slurry với ExDO/DO.**
- `02` §1 có liệt kê file `Data nhiệt độ.csv` (chưa đọc), có thể là nguồn.
- [Hypothesis] Nhiệt độ có thể tác động edge qua hai đường:
  1. Kp (Preston) ↑ → PR ↑ → SR ↑ → ExDO ↑ (đi qua FPSR);
  2. Biến dạng nhiệt của plate → phân bố áp suất theo bán kính (đường mà dressing rule đang dùng).
- **Đề nghị:** mọi test slurry treatment (D13, D18) ghi nhiệt độ slurry và plate (trước/sau batch) làm covariate.

### (d) V1/V2 – covariate
Đồng ý. [Fact] D08 *(digest)* cho thấy V1 và V2 khác nhau **đồng thời** ở nhiều yếu tố:
- speed Up/Low 11/15 vs 8/15;
- slurry flow 1.6 vs 2.0 L/min;
- pad hole Ø6 × 24 vs × 40;
- cooling IN-OUT vs OUT-IN;
- full contact 22 vs 24 °C;
- FPSR sorting 0.9 vs 0.8 µm (skip 1.1);
- dressing 100 kg vs 60/80/100 kg.

⇒ "Factory" phải là **block**. Không thể quy chênh lệch V1/V2 cho một yếu tố riêng lẻ nào. D20 Test 2 ("điều kiện V2, 15/8" + PC2508C-X3) cũng gộp nhiều thay đổi cùng lúc → cùng cảnh báo.
