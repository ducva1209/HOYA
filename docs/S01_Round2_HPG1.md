# Session 01 – FP Program Research · ROUND 2 (HPG1, Ref D20)

> Item mục tiêu: **HPG1**. Ref = **D20** (RS-F V1 Hamai):
> - Program: 650 kg main → M32 650 kg 2:00 → M09 170 kg 0:10 → code 11 100 kg 0:04 8/10; Revo/Rota 2/−3.
> - Speed: **15/11 khi pad < 40 h, 15/8 khi pad > 40 h**.
> - P-time code 50 theo slurry life (trung bình 7.02 min). SR target 0.8 µm.
>
> Nhãn: **[Fact]** số liệu/quan sát có trong tài liệu hoặc file HOYA (*không* hàm ý nhân quả); **[Hypothesis]**; **[New idea]**. Không có thông số test mới.
>
> Nguồn mới trong Round 2: Session 01 đã đọc cấu trúc file **`Tendency ExDO.xlsx`** (Drive, thư mục báo cáo RS-F). Ở bước này chỉ **đếm số dòng/trường để đánh giá độ đủ của dữ liệu**, chưa tính hiệu ứng nào.

---

## 1. Dữ liệu HPG1 cần cho P1-1 và P1-3

### 1.1 Dữ liệu HPG1 hiện có trong repo
| File | Có gì | Độ phân giải | Đủ cho P1? |
|---|---|---|---|
| `01` §2.2–2.3 | Program H10 VA, bảng time theo slurry life | Điều kiện | Không có kết quả |
| `02` §3.1–3.6 | Tổng hợp W37/4M HPG1: baseline V1/V2, ExDO theo slurry life/pad life, simulation SR ↔ ExDO, giảm weight 650 → 600 kg (10 MC), cửa sổ FPSR | **Chỉ số tổng hợp** (Ave/Std/Cpk/NG) | **Không**. Không có dữ liệu theo batch/disk |
| `docs/kb/HPG1_Ref_Condition.md` (D20/D21) | Ref program, P-time theo slurry life, bảng Test 1/2 (không có kết quả) | Điều kiện | Không |

⇒ **Repo không có dữ liệu HPG1 theo batch/disk.** Toàn bộ dữ liệu thô nằm trên Drive.

### 1.2 Cấu trúc `Tendency ExDO.xlsx` (Drive) – kiểm tra của Session 01

**Các sheet [Fact]**

| Sheet | Số dòng | Factory | Thời gian PD | MC |
|---|---|---|---|---|
| `ExDO_Sum` | 2,859 | V1 922 / V2 1,937 | 2026-06 → 2026-08 | V1: 3 MC (2PL-243/244/245) |
| `ExDO_V1` (cột "Cond") | 1,386 | V1 | 2026-06-01 → 2026-08-09 | Nhiều MC (2PL-2xx) |
| `ExDO_Make` | 732 | V1 | 2026-07-14 → 2026-08-11 | 3 MC |

**Các trường có sẵn [Fact]**
- Định danh: SLIPNO, SHIPPING (item code), PDMACHINENO (MC), QCMACHINE (Microxam #208/#209/#301/#303).
- Thời gian: PNO, WEEKNO, PDDATE/SHIFT/TIME, CHMCLIFE, QCDATE/SHIFT/TIME.
- QC: JUDG, DISKNO, QCROUND, tên data sheet, spec (UL 40 / LL −15), QCSTOCKTIME.
- Điều kiện: SLURRY (slurry #), Slurry bin, Pad life bin, Pad life (H).
- Kết quả: **`CSCL EX OD Dub-off(add)_A` và `_B`** (side A/B), cột tổng hợp "ExDO (um)".

**Phát hiện về cấu trúc [Fact]** (quan trọng cho mọi phân tích sau)
1. **Ở V1, mỗi disk được ghi thành 2 dòng.** `ExDO_Sum` V1 có 922 dòng nhưng chỉ 434 SLIPNO duy nhất (411 slip × 2 dòng, 21 × 4, 2 × 8). Cột "ExDO" lấy side A ở 461 dòng và side B ở 461 dòng.
   - ⇒ **N của V1 là số side-value, không phải số disk.**
   - V2 thì mỗi disk 1 dòng, và "ExDO" = side A.
   - ⇒ Khi so V1/V2 (vd `02` §3.1: V1 N = 1,006 / V2 N = 1,937), đơn vị đếm có thể khác nhau → cần kiểm tra trước khi so Std/NG giữa factory.
2. **Header "ExDO (um)" nhưng giá trị là nm** (trùng với side A/B, spec 40/−15). Đây là lỗi nhãn, không phải lỗi dữ liệu.
3. **Item không thuần nhất:** SHIPPING gồm 34 mã GO597B-* và DG97O5* (vd 2PL-243 có DG97O5C02). Mã HPG1 trong các báo cáo PP là GO597B-xx (D01, D03, D05) → cần người dùng xác nhận mã nào thuộc HPG1.
4. **V1 trong `ExDO_Sum` tập trung vào slurry #1:** 508/922 dòng có SLURRY = 1. Phù hợp với giai đoạn study giảm weight ở slurry #1 (`02` §3.6). ⇒ Dữ liệu này có thể đã chứa **cả điều kiện 650 kg lẫn 600 kg**, nhưng **không có cột weight/program**.
5. **Không có:** SR (stock removal), PR, P-time thực, weight, speed/program ID, cột ghi rõ side A/B ↔ upper/lower, nhiệt độ, dressing.
6. **Số lượng theo pad life (V1):**

   | Sheet | Pad < 40 h | Pad > 40 h | Pad = 40 h | Ghi chú |
   |---|---|---|---|---|
   | `ExDO_Sum` V1 | 532 dòng | 388 dòng | 2 | Theo MC: 243 = 146/166; 244 = 190/134; 245 = 196/88 |
   | `ExDO_V1` | 886 | 290 | — | — |

   ⇒ **Cỡ mẫu cho P1-3 về mặt số lượng là có**, nếu speed thực tế theo pad life được xác nhận.

### 1.3 Danh sách dữ liệu cần (P1-1 mediation SR → ExDO; P1-3 Δ side theo pad life)
| # | Trường | Đơn vị | Độ phân giải cần | P1-1 | P1-3 | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | SLIPNO / batch ID / disk position (IN/OUT, carrier #) | — | disk | ✓ | ✓ | SLIPNO có; vị trí trong carrier **thiếu** |
| 2 | MC, line, factory | — | batch | ✓ | ✓ | Có |
| 3 | Item code (xác nhận HPG1) | — | batch | ✓ | ✓ | Có mã, **cần bảng mapping** |
| 4 | ExDO side A, side B | nm | disk × side | ✓ | ✓ | Có |
| 5 | **Quy ước side A/B ↔ upper/lower platen** khi đo Microxam | — | quy ước | — | **bắt buộc** | **Thiếu** |
| 6 | Dub off (A/B), ROR | nm (ROR: đơn vị?) | disk × side | ✓ | ✓ | **Thiếu** trong file này (có thể ở `11. Dub off, ex dub off.xlsx`) |
| 7 | **Stock removal (SR/FPSR)** | µm | batch (tốt nhất: disk) | **bắt buộc** | covariate | **Thiếu**. Có thể ở `Sum HPG1.xlsm` (32 MB, chưa đọc) hoặc dữ liệu thickness PD |
| 8 | P-time thực (code 50) và PR = SR/time | min, µm/min | batch | ✓ | covariate | **Thiếu** |
| 9 | Weight thực (650/600 kg slurry #1) | kg | batch | **bắt buộc** (tách đợt 4M) | covariate | **Thiếu** |
| 10 | Speed thực / program ID (15/11 vs 15/8) | rpm | batch | covariate | **bắt buộc** | **Thiếu**. Hiện chỉ suy ra được từ pad life theo rule D20 → cần xác nhận rule có được tuân thủ |
| 11 | Pad life (h), pad ID / lot | h | batch | ✓ | ✓ | Pad life có; **pad ID thiếu** |
| 12 | Slurry # (slurry life), slurry lot | — | batch | ✓ | ✓ | Có slurry #; lot thiếu |
| 13 | Dressing gần nhất (thời gian, dresser life) | min | batch | covariate | covariate | Thiếu |
| 14 | Nhiệt độ plate/slurry trước-sau batch | °C | batch | covariate | covariate | Thiếu (thư mục "Data nhiệt độ" có trên Drive, chưa đọc) |
| 15 | Incoming: ExDO/Dub off sau PP (RS-PL) cùng disk | nm | disk | covariate (giảm nhiễu) | covariate | Thiếu (D06: PP–FP chênh ~25 nm) |
| 16 | Microxam # và Gage R&R | — | máy đo | ✓ | ✓ | Có Microxam #; **GR&R thiếu** |
| 17 | Lịch sử thay đổi 4M (ngày áp dụng 600 kg, 15/8 theo pad life, end step 8/10…) | ngày | sự kiện | **bắt buộc** | **bắt buộc** | Thiếu |

**Nguồn cần người dùng xác nhận/cung cấp:**
- `Sum HPG1.xlsm` (32 MB, quá lớn để đọc qua connector) → export CSV các sheet có SR/thickness.
- `11. Dub off, ex dub off.xlsx`.
- `Data 1 line ExDO giam weight.xlsx`.
- Program log theo batch (nếu máy Hamai có lưu).
- Quy ước side A/B.

---

## 2. Protocol phân tích offline P1-3 (Δ side A/B, pad < 40 h vs > 40 h trong Ref D20)

### 2.1 Câu hỏi và giả thuyết
- [Hypothesis, từ Round 1 §3.5] Khi Lower − Upper ≠ 2·Revo (15/8, Revo 2), vận tốc tương đối carrier–platen ở hai mặt không cân bằng → removal/edge hai mặt lệch nhau.
- Response chính: **Δ_side = ExDO_A − ExDO_B** (paired theo disk). Phụ: |Δ_side|, Var(ExDO) theo side.
- **Không** kết luận nhân quả: speed trong Ref D20 được gán **theo** pad life → hai yếu tố **trộn lẫn hoàn toàn** ở mức thiết kế.

### 2.2 Chuẩn bị dữ liệu
1. Chuyển V1 sang **wide format theo disk** (1 dòng = 1 SLIPNO + DISKNO với cột A, B). Loại các slip có 4 hoặc 8 dòng (đo lặp) hoặc lấy trung bình, có ghi lại quy tắc. Khóa: SLIPNO + DISKNO + QCROUND.
2. Lọc item = HPG1 (theo bảng mapping, mục 1.3 #3); factory = V1; MC Hamai.
3. Gắn **speed thực** theo program log. Nếu không có log, gắn theo rule D20 và **đánh dấu "suy ra"**. Kết quả trên nhãn suy ra chỉ ở mức Hypothesis.
4. Gắn weight/4M period. **Loại hoặc stratify riêng** giai đoạn 600 kg ở slurry #1.
5. Gắn SR (nếu join được), slurry #, MC, Microxam #, ngày.

### 2.3 Xử lý confounding speed ↔ pad life
| Cách | Mô tả | Mức tách được |
|---|---|---|
| **(a) Regression discontinuity quanh 40 h** | Chỉ dùng cửa sổ hẹp quanh ranh giới (vd pad 30–50 h; độ rộng chọn theo số mẫu, báo cáo độ nhạy với nhiều độ rộng). Model `Δ_side ~ pad_life (liên tục, có thể khác slope hai bên) + 1[pad > 40] + slurry# + (1|MC)`. Hệ số của bước nhảy tại 40 h là ước lượng hiệu ứng đổi speed, **với giả định pad life tác động liên tục** | Tốt nhất có thể trên dữ liệu quan sát. Cần xác nhận ranh giới 40 h thuộc nhóm nào và thời điểm đổi program có đúng 40 h không |
| (b) Pad life liên tục + spline | Toàn dải pad life, kiểm tra có bước nhảy tại 40 h ngoài xu hướng trơn | Bổ trợ cho (a) |
| (c) Đối chứng âm (negative control) | Lặp (a) cho một response **không kỳ vọng** phụ thuộc mặt (vd ExDO trung bình (A+B)/2) và tại ranh giới giả (vd 30 h, 50 h) | Nếu cũng thấy bước nhảy ở ranh giới giả → nghi do pad life/dressing, không phải speed |
| (d) Đối chứng bằng MC/thời kỳ không tách speed | Nếu tồn tại giai đoạn hoặc MC chạy cùng một speed cho mọi pad life (trước khi áp W15, hoặc V2 chạy 15/8 toàn bộ – D08) → so sánh Δ_side quanh 40 h ở nhóm này | Tách được pad life khỏi speed (difference-in-discontinuities). **Cần xác nhận có dữ liệu** |

### 2.4 Kiểm tra trước khi diễn giải
- **Quy ước side A/B ↔ upper/lower:** nếu disk bị lật ngẫu nhiên khi đo, Δ_side vô nghĩa với giả thuyết này → dừng P1-3.
- **Microxam #208 vs #209:** đưa vào model (fixed effect). Nếu có GR&R thì so sánh hiệu ứng với σ_measurement.
- **Đo lặp** (4–8 dòng/slip): dùng để ước lượng repeatability sơ bộ.
- **Cỡ mẫu trong cửa sổ hẹp:** báo cáo n theo MC × phía ranh giới; không chạy nếu một bên < ngưỡng tối thiểu do người dùng/Master chốt.

### 2.5 Output
- Bảng ước lượng (bước nhảy, CI) cho (a)–(d).
- Biểu đồ Δ_side theo pad life có đánh dấu 40 h, theo MC.
- Kết luận được phép:
  - "có / không có tín hiệu bất đối xứng tại ranh giới đổi speed, sau khi kiểm soát pad life liên tục";
  - **không** kết luận "15/8 gây lệch hai mặt".

### 2.6 Protocol P1-1 (mediation SR → ExDO trên HPG1) – tóm tắt
- Dữ liệu: như 1.3, **bắt buộc có SR theo batch và weight/4M period**. Nguồn chính là giai đoạn **650 vs 600 kg ở slurry #1** (`02` §3.6, HPG1 10 MC): đây là thay đổi program duy nhất trên HPG1 FP có dữ liệu lớn.
- Model:
  - `ExDO ~ weight + SR + slurry# + pad_life + side + (1|MC)`;
  - mediation: weight → SR → ExDO;
  - so sánh hệ số weight trước/sau khi thêm SR.
- Bổ sung: lặp lại phân tích cho simulation test "giảm weight + bù time giữ SR" (`02` §3.4 hướng 3, 1 MC) nếu có raw data.
- Không dùng Cond 4 (GD7S) cho P1-1.

---

## 3. Phác thảo P2-1 cho HPG1 (A0/B0 = D20) và safe check

### 3.1 Khối step (chỉ dùng khối đã có trong tài liệu)
| Yếu tố | Mức 0 (Ref D20) | Mức 1 (khối đã chạy ở nơi khác) | Đã chạy trên HPG1 FP? |
|---|---|---|---|
| **A – phần sau main** | M32 2:00 @ 650 kg + M09 0:10 @ 170 kg (speed theo pad life) | Sub step 2:00 @ 450 kg (+ 1:00 @ 300 kg) theo Cond 4 (DK9, GD7S HLAO) | **Không** |
| **B – end step** | code 11 0:04 @ 100 kg 8/10 | Chuỗi 100 kg 0:30 8/10 → 0:01 4/5 theo Cond 4 | **Không** (chỉ 8/10 đã chạy) |

- [Fact] B0 của HPG1 (D20) **đã chính là** end step "không giảm tốc đột ngột" kiểu D11 (8/10, không có bước 15 → 4). ⇒ Lợi ích B quan sát ở GD7S (D11: bỏ bước 4/8) **có thể đã có sẵn** trong Ref HPG1. [Hypothesis]
- ⇒ Với HPG1, giá trị kỳ vọng của B1 thấp hơn so với GD7S. **Đề xuất thu hẹp P2-1 cho HPG1 thành chủ yếu yếu tố A** (A0 vs A1, B giữ B0). Thiết kế 2 × 2 chỉ chạy nếu dữ liệu defect HPG1 (OSA/Z-channel theo step/side) cho thấy B0 vẫn còn vấn đề.
- Trước P2-1, nên có kết quả P1-1. Nếu ExDO HPG1 đi chủ yếu qua SR, thì có thể đạt mục tiêu của A1 bằng cách điều khiển FPSR (P-time code 50, §4) mà không cần đổi khối step.

### 3.2 Khung thiết kế (khi đi tiếp)
- Đơn vị: batch; block = MC × pad stratum (< 40 h / > 40 h, vì speed main khác nhau) × cửa sổ slurry life.
- Chạy **song song** Ref và Test trên các MC khác nhau cùng kỳ (tránh so trước/sau như deck v20), hoặc crossover theo pad life nếu được phép.
- Response:
  - Primary: ExDO A/B, Dub off.
  - Mediator: SR.
  - Constraint: PR, HMS Wq, SectorMax OD (theo pad life), OSA/Z-channel, disk stick joban, capacity.
- Cỡ mẫu: tính từ σ batch và σ MC của P1-1/P1-3. Chưa tính ở đây.

### 3.3 Danh sách safe check cần maintenance/maker xác nhận (trước mọi run A1 trên HPG1)
| # | Hạng mục | Lý do |
|---|---|---|
| S1 | Khả năng của máy Hamai RS-F V1 chạy **chuỗi step mới** (số step tối đa, thời gian tối thiểu mỗi step, tốc độ ramp load/speed giữa các step) | A1 thêm bước 450 kg/300 kg và bỏ M09 170 kg |
| S2 | Giới hạn load cho phép trên joban/carrier ở dải 100–650 kg (bao gồm 300/450 kg) với **carrier EG 0.4T / SUS 0.45T** của HPG1 | Thay đổi tải trung gian; carrier HPG1 có life và độ dày riêng (D20) |
| S3 | Tổ hợp speed **10/4** (Lower/Upper) ở 300 kg: chiều quay, rung, tương thích với Revo/Rota 2/−3 | Bước này trong Cond 4 có upper giảm 9 → 4 (Round 1 §3.4) |
| S4 | Speed main 15/9 (Cond 4) vs 15/11 / 15/8 (D20): có cần giữ quy tắc pad life của D20 không | Rủi ro OD rough khi pad > 40 h (D09) |
| S5 | Ảnh hưởng tới **disk stick upper joban** khi kết thúc ở 4/5 | D11: hiện tượng này tăng khi end step thay đổi |
| S6 | Ảnh hưởng tới **slurry flow / circulator stop 10 s** (D20) khi tổng thời gian chu kỳ thay đổi | Đồng bộ với hệ cấp slurry |
| S7 | Interlock/alarm và rủi ro vỡ disk/carrier khi đổi load giữa chu kỳ | An toàn thiết bị |
| S8 | Thời điểm/điều kiện **dressing** khi chạy program test (giữ theo D20) | Tránh confounding với dressing |

---

## 4. Interface với Session 02: bù P-time code 50 theo bin slurry life

**Mục tiêu:** giữ FPSR trong cửa sổ (0.70–0.85 µm, target 0.8 – `02` §3.5, cửa sổ HPG1) ở **mọi** bin slurry life khi slurry treatment làm PR thay đổi.

**Đầu vào từ Session 02** (theo từng bin slurry life của D20: 1 / 2–6 / 7–11 / 12–19 / 20–24 / 25–30):
- PR_ref(bin) và PR_treat(bin) (µm/min), kèm CI và n.
- Nếu có: PR theo pad stratum (< 40 h / > 40 h), vì speed khác nhau làm PR khác (D09: 15/8 thấp hơn 15/11 khoảng 8.8–9%).

**Logic (S01):**
1. Tách removal của các bước cố định (code 00 0:10, code 32 2:00 @ 650 kg, code 09 0:10 @ 170 kg) khỏi phần biến thiên code 50.
   - Ước lượng PR riêng cho phần cố định chỉ được nếu có dữ liệu SR theo P-time khác nhau.
   - Nếu không có, dùng giả định **PR không đổi trong chu kỳ** và ghi rõ đây là giả định.
2. t_code50_new(bin, pad stratum) = [SR_target − SR_fixed(bin)] / PR_treat(bin, stratum).
3. **Ràng buộc:**
   - (i) Không thấp hơn P-time ngắn nhất đã chạy an toàn trên HPG1 FP. [Fact] `02`: 3.5 min → HMS Wq xấu; D20: tối thiểu 6 min tổng.
   - (ii) SR dự báo nằm trong cửa sổ ở **mọi** bin, không chỉ trung bình.
   - (iii) Kiểm tra lại HMS Wq, SectorMax OD và OD rough theo pad stratum.
4. **Xác nhận:** chạy bảng mới song song với Ref, đo SR theo bin. Nếu SR lệch target quá ngưỡng (ngưỡng do PE chốt) thì hiệu chỉnh lại PR(bin).
5. **Đầu ra cho Master:**
   - Bảng P-time đề xuất theo bin (chỉ sau khi có PR đo thực);
   - capacity thay đổi = Σ(Δt × số batch/bin).

**Đầu vào nhận từ Session 02** (`S02_Round2_HPG1.md`, c0f7a43):
- PR_rel theo bin, lấy bin 2–6 làm mốc: 0.92 / 1.00 / 0.92 / 0.86 / 0.80 / 0.75.
- Các giá trị này được suy ra từ P-time của D20 [Hypothesis], và chỉ hợp lệ nếu (i) SR đạt target ở mọi bin và (ii) "Time mài gốc" chính là thời gian polish chính.

**"Time mài gốc" trong D20 ứng với step nào?** Không tài liệu nào định nghĩa trực tiếp. Bằng chứng gián tiếp [Fact] **không nhất quán**:

| Nguồn | Nội dung | Gợi ý |
|---|---|---|
| `01` §2.2 (file 13.Aug.2026 H10 VA) | Program tách riêng: M00 "fixed" 4:00 (slu 2–15) / 6:00 (slu 16–30/40), **M50 "variable time theo slurry life"**, M32 2:00 @ 650 kg | Phần thay đổi theo slurry life có thể **chỉ là M50**, còn M00/M32 cố định |
| D20 bảng program | Bước 05 code 50 ghi "main" (không ghi thời gian); bước 04 code 00 0:10; bước 06 code 32 2:00 | Bảng P-time (6–8 min) đi kèm bước code 50 |
| Deck v20 DK8 (GD7S) | Ref: "Polishing time (ave) 7.02 min" = "Total time 7.02". Cond 1: P.time 6.46 + sub step 2 min = total 8.46 | Với Ref GD7S, bước 2:00 tải cao (550 kg) **nằm trong** "polishing time"; với Cond 1–4, sub step 450 kg 2 min **nằm ngoài** |
| D12 | "Polishing time (ave): HPG1 ~7.02 min" | Cùng con số với bảng D20, không nói rõ gồm step nào |

- **Hệ quả cho logic bù:** nếu "Time mài gốc" gồm cả M32 2:00 (và các bước 0:10), thì tỷ lệ PR_rel do S02 suy ra bị **giảm nhẹ** (phần cố định làm loãng tỷ lệ). Ngoài ra t_code50_new phải trừ đúng phần cố định.
- **Người dùng xác nhận trực tiếp (2026-12-17): "Time mài gốc" = thời gian của riêng M code 50.**
  - Đính chính bản trước: bản trước, theo thông tin chuyển qua Master, ghi là "toàn bộ program". Bản đó đã bị thay thế.
  - Hệ quả: bảng 6.5 / 6 / 6.5 / 7 / 7.5 / 8 min (trung bình 7.02) là thời gian code 50. Các bước cố định nằm **ngoài** bảng này.

**Tính lại** (chỉ phép tính số học trên các số của D20; các giả định ghi rõ bên dưới)

Tổng thời gian các bước cố định trong D20 = 0:10 + 0:01 + 0:10 + 0:10 + 2:00 + 0:10 + 0:04 + 0:03 + 0:01 = **2:49**. Trong đó các bước ở 650 kg là 04 + 06 = 2:10.

| Bin slurry life | Code 50 (D20) | Tổng program = code 50 + 2:49 | Thời gian ở 650 kg = code 50 + 2:10 | PR_rel* (mốc bin 2–6) | PR_rel S02 (chỉ code 50) |
|---|---|---|---|---|---|
| 1 | 6:30 | 9:19 | 8.67 min | 0.94 | 0.92 |
| 2–6 | 6:00 | 8:49 | 8.17 min | 1.00 | 1.00 |
| 7–11 | 6:30 | 9:19 | 8.67 min | 0.94 | 0.92 |
| 12–19 | 7:00 | 9:49 | 9.17 min | 0.89 | 0.86 |
| 20–24 | 7:30 | 10:19 | 9.67 min | 0.84 | 0.80 |
| 25–30 | 8:00 | 10:49 | 10.17 min | 0.80 | 0.75 |

\* PR_rel* = 8.17 / (thời gian ở 650 kg). **[Hypothesis]**, chỉ đúng nếu cả ba giả định sau cùng đúng:
- (a) SR đạt cùng target ở mọi bin.
- (b) Removal ở các bước tải thấp (100/170 kg, tổng 0:24) không đáng kể so với các bước 650 kg.
- (c) PR không đổi trong một chu kỳ.

Khi tính cả 2:10 ở 650 kg (bước 04 và M32), mức suy giảm PR theo slurry life **nhỏ hơn** so với khi chỉ tính code 50 (bin 25–30: 0.80 so với 0.75). Lý do: bước M32 2:00 cố định đóng góp removal như nhau ở mọi bin.

**Logic bù (cập nhật):**
- t_code50_new(bin, stratum) = [SR_target − SR_fixed] / PR_treat(bin, stratum).
- SR_fixed = removal của các bước cố định có quay; theo giả định (b) xấp xỉ bằng PR_treat × 2:10.
- Thứ cần thay trong program chính là **thời gian code 50**. Các bước cố định giữ nguyên.
- Ràng buộc §4 (P-time tối thiểu, SR trong cửa sổ ở mọi bin, HMS Wq/SectorMax OD/OD rough) áp lên thời gian code 50 mới **và** tổng program (= code 50 + 2:49).
- Lưu ý: P-time tối thiểu "3.5 min" của `02` (HPG1 slurry #1) cần làm rõ đó là code 50 hay tổng program trước khi dùng làm ràng buộc.

**Rủi ro:**
- PR_treat có thể thay đổi **độ dốc** theo slurry life → không dùng một % chung.
- Nếu treatment cũng làm đổi edge shape (không chỉ PR), bù FPSR không đủ → vẫn cần đo ExDO trực tiếp.

---

## 5. Câu hỏi cho người dùng (Round 2)
1. Danh sách mã SHIPPING thuộc HPG1 (GO597B-* có phải toàn bộ HPG1 không; DG97O5* là gì?).
2. ~~"H10-GG597B" trong deck v20 có phải là GO597B (HPG1) không?~~ → **Người dùng trả lời (qua Master, 2026-12-17): KHÔNG.**
   - Background HLAO của deck v20 (DK2–3, DK6) **không phải** dữ liệu HPG1.
   - Toàn bộ deck v20 được giữ là bằng chứng **khác item**.
3. Quy ước side A/B ↔ upper/lower khi đo Microxam (disk có bị lật ngẫu nhiên không).
4. Export CSV từ `Sum HPG1.xlsm` (sheet có SR/thickness), `11. Dub off, ex dub off.xlsx`, `Data 1 line ExDO giam weight.xlsx`; program log theo batch nếu có.
5. Ngày áp dụng: weight 600 kg slurry #1; speed 15/8 theo pad life (HPG1); end step 8/10 (HPG1).
6. Có MC/giai đoạn HPG1 nào chạy một speed duy nhất cho mọi pad life không (cho §2.3 (d))?
7. Có GR&R Microxam #208/#209/#301/#303 không?
8. ~~"Time mài gốc" trong D20 gồm những step nào?~~ → **Người dùng xác nhận trực tiếp: chỉ M code 50** (§4; thay thế bản trước ghi "toàn bộ program").
9. Mốc "3.5 min / 4.5 min / 5.5 min" trong các test HPG1 slurry #1 (`02` §3.4) là thời gian code 50 hay tổng program?

---

## 6. Cập nhật sau đính chính: Ref hiện hành theo 3 tier pad life và P.rate thực đo

**Nguồn:** Master chuyển (KB da1139f), gồm (i) ảnh Ref hiện hành người dùng gửi, (ii) raw `Sum_HPG1_V7.xlsm`, sheet P.rate, Ref, 1 MC 2PL-254. **Session 01 chưa tự đối chiếu bản gốc.**

### 6.1 Thời gian code 50 theo tier [Fact – theo Master]
| Tier pad life | Slurry 1 | 2–6 | 7–11 | 12–19 | 20–24 | 25–30 | Trung bình | Speed step 03–07 |
|---|---|---|---|---|---|---|---|---|
| ≤ 20 h (P1) | 4.5 | 6 | 6.5 | 7 | 7.5 | 8 | 6.95 | 15/11 |
| 20–40 h (P2) | 4.5 | 5.5 | 6 | 6.5 | 7 | 7.5 | 6.47 | 15/11 |
| > 40 h (P3) | 4.5 | 6.5 | 7 | 7.5 | 8 | 8.5 | 7.43 | 15/8 |

- Step 08 là 8/10 ở mọi tier.
- Ref hiện hành **khác D20** ở hai điểm: slurry 1 = 4.5 min (D20: 6.5), và có 3 tier thay vì 2.
- ⇒ Mọi phép bù code 50 phải tính **theo tier × bin**. Bảng PR_rel trong §4 (tính trên D20) được thay bằng 6.2.

### 6.2 PR_rel thực đo [Fact – theo Master; 1 MC, SR phân giải 0.1 µm, đếm theo slip]
| Tier | 1 | 2–6 | 7–11 | 12–19 | 20–24 | 25–30 |
|---|---|---|---|---|---|---|
| ≤ 20 h | 1.15 | 1 | 0.88 | 0.83 | 0.78 | 0.74 |
| 20–40 h | 1.17 | 1 | 0.90 | 0.82 | 0.80 | 0.71 |
| > 40 h | 1.22 | 1 | 0.93 | 0.87 | 0.83 | 0.74 |

**Đối chiếu với bảng thời gian** [phép tính trên các số ở trên; Hypothesis]:
- P.rate được định nghĩa = SR / thời gian code 50. Nếu SR không đổi giữa các bin, PR_rel phải bằng t50(2–6) / t50(bin).
- Bin 25–30, tier ≤ 20 h: 6/8 = 0.75 so với thực đo 0.74 → phù hợp với SR gần như không đổi ở cuối slurry life.
- Bin slurry 1: 6/4.5 = 1.33 so với thực đo 1.15 → SR ở slurry 1 **thấp hơn** bin 2–6 khoảng 14% (1.15/1.33). Tương tự cho tier 20–40 h (5.5/4.5 = 1.22 so với 1.17) và tier > 40 h (6.5/4.5 = 1.44 so với 1.22).
- Kết quả này cần đối chiếu với `02`. Báo cáo W37 (HPG1) ghi SR slurry #1 **cao hơn** target 14.9% *trước* khi giảm weight/time. Ref hiện hành dùng 4.5 min ở slurry 1, nên có thể chính là kết quả của action đó.
- ⇒ **Cần kiểm tra trên nhiều MC trước khi kết luận.** Chỉ có 1 MC, và SR phân giải 0.1 µm là thô so với chênh lệch cần thấy.

### 6.3 Logic bù code 50 (dạng dùng trực tiếp P.rate thực đo)
- Ký hiệu: t50 = thời gian code 50; t_f = thời gian cố định có removal; r = tốc độ removal thực.
  - P = SR / t50 = r · (t50 + t_f) / t50 ⇒ r = P · t50 / (t50 + t_f).
- Giữ SR_target với PR mới r_treat(tier, bin): **t50_new = SR_target / r_treat − t_f**.
- t_f: dùng 2:10 (các bước 650 kg) theo giả định (b) ở §4. Kiểm tra độ nhạy với t_f = 2:34 (mọi bước có quay).
- Ràng buộc như §4, kiểm tra **theo từng tier**. Lưu ý tier > 40 h chạy 15/8 (P.rate thấp hơn, OD rough).
- Đầu vào S02 cần cho mỗi treatment: r_treat hoặc P_treat theo **tier × bin**, đo trên ≥ 2 MC.

### 6.4 Đầu vào bổ sung (Master chuyển, 2026-12-17)
- **Mốc 3.5 / 4.5 / 5.5 min ở `02` §3.4 là thời gian code 50** (người dùng xác nhận qua Master). Tổng program tương ứng = mốc + 2:49. Câu hỏi §5 #9 đã có câu trả lời. Ràng buộc "3.5 min → HMS Wq xấu" là ràng buộc trên **code 50**.
- **S02 [SH; 1 MC 2PL-254; SR phân giải 0.1 µm]:**
  - Tỷ lệ "P.rate thực / PR_rel cần để bù đủ" ở các bin 7–11 → 25–30 nằm trong khoảng 0.95–1.02 ở cả 3 tier. ⇒ Bảng code 50 hiện hành **bù gần đủ** cho mức PR giảm theo slurry life.
  - Riêng slurry 1, tỷ lệ là 0.85–0.96 ⇒ SR ở slurry 1 có thể thấp hơn bin 2–6 khoảng 4–15%. Phù hợp với 6.2.
- **Hệ quả cho P1-1 [Hypothesis]:**
  - Nếu SR ở cuối slurry life đã được giữ gần target, nhưng ExDO vẫn giảm sau slurry #20 trong giai đoạn Ref hiện hành, thì phần giảm ExDO cuối life **không giải thích được chỉ bằng FPSR**. Khi đó cần thêm thành phần "shape" do slurry/pad (vd pad clogging làm đổi phân bố áp lực).
  - Kiểm định trong P1-1: thêm `slurry#` (hoặc spline) **sau khi đã có SR** trong model. Hệ số còn lại khác 0 là chỉ báo của thành phần shape.
  - Dữ liệu cần: ExDO theo slurry life trong giai đoạn Ref hiện hành (07–11/2026) cùng với SR theo batch. Theo S02, sheet DO của `Sum_HPG1_V7` có 1,308 giá trị (Ref 776 / Test 532) → cần trích dạng **tổng hợp theo tier × bin** (không đưa dữ liệu cấp slip vào repo).
  - W37 (`02`) thuộc Ref cũ (slurry 1 = 6.5 min) → không dùng trực tiếp làm baseline cho Ref hiện hành.
