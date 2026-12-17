# Round 2 — Additive Slurry FP, item HPG1 (Session 02; branch `claude/session1-additive`)

> Ngày 2026-12-17. **Item mục tiêu: HPG1** (người dùng chốt qua Master).
> Baseline = Ref D20 (`docs/kb/HPG1_Ref_Condition.md`):
> - SIH-18PH 19%; citric 0.65% + Na3PO4 0.65%; Na2SO4 10% dùng 0.50%; **PC2508C-X3 15 mL/tank 9 kg** (đang dùng, người dùng xác nhận);
> - pH 2 (H2SO4 5%; refill 5 mL/batch); life 30 B (9 L); flow 1.6 ± 0.3 L/min;
> - filter tại máy inlet 1 µm (1000 batch) / outlet 0.1 µm (4000 batch); "circulator stop 10 s";
> - speed pad < 40 h 15/11, > 40 h 15/8.
>
> Chỉ hệ SiO2. Polishing program **khóa**. Không tạo số liệu. Không đặt nồng độ, năng lượng hay mức thông số mới. Mọi lượng chưa có nguồn ghi là **"theo SOP lab / cần xác nhận"**.
> Nhãn: **[CF]** CONFIRMED FINDING · **[SH]** SCIENTIFICALLY SUPPORTED HYPOTHESIS · **[EV]** EXPERIMENTAL VALIDATION REQUIRED.
> Ưu tiên theo đề xuất của Master: R1 P1; R2 P1 (lab); R3 P2 (gate); R4 P3 cho HPG1 (pH 2); R5 P3.

---

## 0. Tóm tắt
1. **R1 không dùng được filter outlet 0.1 µm của máy làm mẫu theo slurry life.** Filter đó thay mỗi 4000 batch, tức tích lũy hơn 100 slurry life [CF – D20]. Cặn trên đó chỉ cho thành phần **tích phân**.
   - Mẫu theo slurry life phải lấy bằng **lọc offline** một thể tích slurry tại mỗi điểm #1…#30 qua màng 0.1 µm ở lab.
   - "Ref" của R1 là **trục slurry life trong chính điều kiện D20** (#0 slurry tươi → #30), kèm các đối chứng: blank slurry tươi (có PC2508C-X3), blank nước rửa, và item không chứa Ba (nếu xác nhận được thành phần glass).
2. **Tiêu chí BaSO4** gồm 4 điều kiện, cần ≥ 3/4:
   - (i) Ba và S đồng vị trí trên cùng hạt sau khi rửa bỏ sulfate tan;
   - (ii) hình thái tinh thể, không phải cầu silica;
   - (iii) Ba trong cặn tăng theo slurry life;
   - (iv) tích hoạt độ ion {Ba²⁺}{SO4²⁻} của dịch lọc đạt hoặc vượt Ksp(BaSO4).
   - XRD barite nếu đủ khối lượng cặn là xác nhận độc lập.
   - **Tiêu chí aggregation silica:** cặn chủ yếu Si/O, hình cầu dính kết, LPC/PSD tail tăng theo life, không có Ba đồng vị trí.
3. **Bẫy cần tránh:** PC2508C-X3 chưa có TDS. Nếu đây là polymer chứa sulfonate thì **S trong EDX không đặc hiệu cho BaSO4** ⇒ bắt buộc có blank slurry tươi chứa PC2508C-X3.
4. **R2 lab** có 4 arm:
   - Ref;
   - US mức 6 có làm mát giữ nhiệt độ;
   - US mức 6 không làm mát (lặp lại D13);
   - **gia nhiệt không US** đến đúng nhiệt độ mà arm "US không làm mát" đạt được.
   - Bù nước theo **khối lượng**, xác nhận bằng % solid. Cần 10 thông tin thiết bị (§2.5) trước khi chạy.
5. **PR theo slurry life cho HPG1:**
   - Nguồn duy nhất có số theo bin là bảng **P-time theo slurry life trong D20** (6.5 / 6 / 6.5 / 7 / 7.5 / 8 min).
   - Chỉ số PR tương đối suy ra từ bảng này **chỉ hợp lệ** nếu SR được giữ không đổi và P-time là thời gian polish chính. Cả hai điều kiện chưa được xác nhận, và W37 cho thấy SR **không** giữ được ở cuối life.
   - ⇒ Bảng §3 là **đầu vào tạm** cho Session 01. Cần raw SR/P-time theo batch để thay thế.

---

## 1. Protocol R1 — Phân biệt silica aggregation và BaSO4/ion theo slurry life (HPG1)

### 1.1 Mục tiêu và câu hỏi
- Q1: Pha rắn 0.1–1 µm tích lũy theo slurry life của HPG1 là gì (silica aggregate, BaSO4, glass debris, khác)?
- Q2: Ion leach (Ba, Ca, Mg, Al, Na, K, Si) và SO4²⁻ tăng như thế nào theo slurry life? Có đạt điều kiện bão hòa BaSO4 không?
- Q3: Thay đổi slurry (Q1, Q2) có đi trước hoặc cùng lúc với điểm gãy ExDO/SR sau slurry #20 (`02` §3.2) không?
- Đây là nghiên cứu **quan sát** (chỉ lấy mẫu, không đổi program/slurry); không tốn giờ máy.

### 1.2 Thiết kế lấy mẫu
| Hạng mục | Đề xuất | Cơ sở |
|---|---|---|
| Item / điều kiện | HPG1, đúng Ref D20 | Item mục tiêu |
| Điểm slurry life | **#0** (slurry tươi đã pha, trước batch 1), **#1, 5, 10, 15, 20, 25, 30** | #1–30 theo yêu cầu Master; #0 là blank nội tại |
| Thời điểm trong batch | Lấy **ngay sau khi batch kết thúc**, trước refill H2SO4 của batch kế tiếp; ghi thời gian | Tránh lẫn ảnh hưởng của refill; refill làm thay đổi pH và SO4 |
| Vị trí lấy | Tank slurry tại máy (điểm lấy cố định, ghi rõ trước hay sau filter outlet) | Cần quy ước cố định; sau filter 0.1 µm thì pha rắn > 0.1 µm đã bị giữ một phần ⇒ **ưu tiên lấy trước filter (tank return)** |
| Tầng pad life | Ít nhất 1 slurry life ở pad < 40 h và 1 ở pad > 40 h | Speed đổi theo pad life (covariate, Round 1 §8.4) |
| Lặp lại | ≥ 2 MC × ≥ 2 slurry life mỗi tầng pad (cỡ pilot; σ chưa biết) | n cuối cùng tính lại sau pilot (S1 §8.7) |
| Ghi kèm | MC, pad ID và pad life (h), slurry life #, P-time, SR batch, refill acid (mL), pH đo, nhiệt độ slurry, thời điểm pha, tổng thời gian dừng tuần hoàn | Aging covariate (Round 1 §9.2) |

**Đối chứng (vì filter 0.1 µm đã có trong Ref):**
| Đối chứng | Vai trò |
|---|---|
| C0 – Slurry #0 (tươi, đủ thành phần D20 gồm PC2508C-X3) | Nền: Si, Na, S (từ Na2SO4/H2SO4 và có thể từ PC2508C-X3), P (phosphate) có sẵn. **Mọi tín hiệu theo life so với C0** |
| C1 – Dung dịch nền không có silica (buffer + Na2SO4 + PC2508C-X3, pH 2), lọc giống mẫu | Blank màng lọc và cặn muối khô. Phát hiện S/Na/P do muối kết tinh khi sấy |
| C2 – Màng lọc mới chưa dùng | Blank màng (nền nguyên tố của vật liệu màng) |
| C3 – (Tùy chọn) Item không chứa Ba, cùng hệ slurry | Đối chứng âm cho Ba. **Chỉ dùng khi có thành phần glass** của item đó (GD7S chưa có thành phần; D20 Test 2 cho thấy slurry GD7S khác HPG1 ở PC2508C-X3) |
| C4 – (Tích phân) Cặn trên filter outlet 0.1 µm và inlet 1 µm của máy khi thay theo lịch | Thành phần tích lũy dài hạn; không phân giải theo life; có đủ khối lượng cho XRD |
| C5 – Pad: pad mới và pad hết life (≤ 70 h) cùng MC | SEM/EDX pore clogging (giả thuyết W37) |

### 1.3 Xử lý mẫu và phép đo
Mỗi điểm lấy mẫu được chia thành các phần (aliquot) xử lý ngay:

| Aliquot | Xử lý ngay tại chỗ | Phép đo | Ghi chú |
|---|---|---|---|
| A – Nguyên mẫu | Không xử lý; nắp kín; nhiệt độ ổn định; **không đông lạnh** (đông lạnh làm keo tụ colloidal silica [CF – kiến thức chuẩn]) | pH, conductivity (đo ngay); PSD (DLS) + **LPC > 0.5 / > 1 µm**; % solid (sấy khối lượng); turbidity | PSD/LPC đo trong khoảng thời gian cố định sau lấy mẫu, ghi lại (cùng cho mọi mẫu) |
| B – Dịch không chứa hạt | **Tách rắn ngay**: ly tâm (điều kiện theo SOP lab) rồi lọc qua màng nhỏ nhất lab có (0.04 µm hoặc ultrafiltration) | ICP-OES/MS: Ba, Ca, Mg, Al, Na, K, Si (+ Fe, Ni, Cr nếu cần cho R2); **IC: SO4²⁻**, PO4, citrate (nếu có); **silica hòa tan** (molybdate) | Tách ngay vì leach và kết tủa vẫn tiếp diễn sau khi lấy mẫu [SH]. Silica molybdate-reactive đo sớm (đổi theo polymer hóa) |
| C – Cặn trên màng | Lọc **thể tích V_f cố định** (ghi lại) qua màng 0.1 µm; **rửa bằng nước DI** để loại muối tan (Na2SO4, phosphate, citrate); sấy nhẹ | SEM (hình thái) + **EDX mapping** (Ba, S, Si, O, Ca, Mg, Al, Na, P); khối lượng cặn/V_f | Rửa DI không hòa tan BaSO4 (Ksp ~10⁻¹⁰ [CF]); hòa tan được Na2SO4 và phần lớn muối nền. Thể tích rửa giữ cố định cho mọi mẫu; so sánh với blank C1 |
| D – Lưu | Giữ một phần A và B | Phân tích lại hoặc bổ sung | Ghi điều kiện lưu |

**Lượng mẫu:** theo yêu cầu tối thiểu của từng phép đo trong SOP lab (ICP, IC, DLS/LPC, molybdate, SEM), nhân với số lặp phép đo, cộng dự phòng. Lấy một lần duy nhất tại mỗi điểm rồi chia aliquot.
- Lưu ý: tổng thể tích lấy trên toàn life là một phần của 9 L slurry. Lượng lấy ra **làm giảm thể tích tuần hoàn**, nên phải được Session 01/production chấp nhận và ghi lại.
- Nếu thể tích lấy đáng kể, đây là confounding với PR [SH]. Phương án: chỉ lấy trên MC dành cho nghiên cứu, và đánh dấu các batch này trong dữ liệu.

### 1.4 Phân tích và tiêu chí quyết định
| Bằng chứng | BaSO4 / ion | Silica aggregation | Glass debris |
|---|---|---|---|
| EDX cặn (sau rửa) | **Ba và S đồng vị trí** trên cùng hạt; tỷ lệ nguyên tử Ba:S gần nhau (EDX bán định lượng) | Chủ yếu Si/O; không có Ba đồng vị trí | Si/O kèm Ba/Ca/Mg/Al **phân bố cùng nhau, không có S** (thành phần glass) |
| SEM hình thái | Tinh thể có cạnh/góc, khác hạt cầu | Cụm hạt cầu dính kết | Mảnh vỡ góc cạnh, kích thước rộng |
| Theo slurry life | Ba (và S, sau khi trừ C0/C1) trong cặn tăng | LPC/PSD tail tăng; khối lượng cặn Si/O tăng | Khối lượng cặn tăng theo removal tích lũy |
| Dịch lọc (aliquot B) | Ba hòa tan thấp/không tăng tương ứng với lượng leach, trong khi SO4 dư; **IAP ≥ Ksp** | Si hòa tan có thể tăng; ion không đổi tính chất | Ion tăng theo removal |
| Xác nhận độc lập | **XRD barite** trên cặn tích phân C4 (nếu đủ khối lượng); pad C5 có Ba+S trong pore | — | — |

- **Tính bão hòa:** từ Ba²⁺ (ICP) và SO4²⁻ (IC) của aliquot B, tính chỉ số bão hòa SI = log(IAP/Ksp) bằng chương trình speciation (ví dụ PHREEQC) có hệ số hoạt độ cho ionic strength cao. Thành phần nền (Na, phosphate, citrate) lấy từ đo thực tế. Không giả định số.
- **Quy tắc kết luận (đề xuất):**
  - **BaSO4 xác nhận:** ≥ 3/4 tiêu chí (EDX đồng vị trí, hình thái, tăng theo life, SI ≥ 0), hoặc XRD barite dương tính.
  - **Aggregation chiếm ưu thế:** cặn Si/O tăng theo life, LPC tăng, không có Ba+S đồng vị trí.
  - **Cả hai:** báo cáo tỷ lệ bán định lượng.
  - Mọi kết luận ghi **[CF – HOYA HPG1]** chỉ sau khi đủ ≥ 2 MC.
- **Liên kết với PR/ExDO:** mixed model `SR ~ marker(t) + pad_stratum + (1|MC)` cho từng marker (LPC, Ba trong cặn, SI, Si hòa tan); kiểm tra marker có đổi trước hoặc tại slurry #20 (segmented regression, `02` §5.1).

### 1.5 Rủi ro và hạn chế
- EDX bán định lượng; hạt < 0.5 µm khó phân giải ⇒ dùng mapping và nhiều trường nhìn, ghi số trường.
- **S không đặc hiệu** nếu PC2508C-X3 chứa S ⇒ C0/C1 bắt buộc; ưu tiên TDS/SDS PC2508C-X3.
- Ba cũng có trong glass debris ⇒ phân biệt bằng S đồng vị trí và hình thái.
- Lấy mẫu trước filter outlet có thể chưa đại diện cho phần tiếp xúc pad. Có thể bổ sung mẫu tại điểm cấp lên joban nếu tiếp cận được.
- EHS: chỉ lấy mẫu slurry sản xuất, **không spike Ba** (S1 §8.1).

---

## 2. Protocol lab R2 — Ultrasonic mức 6 có kiểm soát nhiệt độ và nước

### 2.1 Mục tiêu
Tách hiệu ứng **dispersion thật** của ultrasonic khỏi (a) tăng nhiệt độ và (b) bốc hơi (tăng % solid) đã đi kèm trong D13 (25 → 31 °C; mức 9 "slurry dry") [CF – D13].

### 2.2 Vật liệu
- **M2 (chính):** slurry HPG1 đã dùng ở slurry #20–30 theo D20 (lấy cùng đợt R1, aliquot A). Lý do: vấn đề AOI/PR nằm ở cuối life.
- **M1:** slurry HPG1 tươi #0 (đủ thành phần D20, gồm PC2508C-X3).
- Một lô M2 lớn được chia đều cho các arm (giảm biến động giữa mẫu).

### 2.3 Các arm (mức US chỉ dùng mức 6 đã chạy trong D13; không đặt mức mới)
| Arm | Ultrasonic | Nhiệt độ | Nước | Mục đích |
|---|---|---|---|---|
| A0 – Ref | Không | Giữ ở T_ref | Bù theo khối lượng | Baseline |
| A1 – US + làm mát | Mức 6 | Giữ ở T_ref (bể ổn nhiệt/áo làm mát) | Bù theo khối lượng | **Hiệu ứng dispersion thuần** |
| A2 – US không làm mát | Mức 6 | Tự do; ghi đường T(t) | Bù theo khối lượng | Lặp lại D13 (trừ phần bốc hơi) |
| A3 – Gia nhiệt không US | Không | Theo **đường T(t) đo được ở A2** | Bù theo khối lượng | **Hiệu ứng nhiệt thuần** |
| (A4 – tùy chọn) US không làm mát, không bù nước | Mức 6 | Tự do | Không bù | Ước lượng phần do bốc hơi |

- **T_ref:** dùng nhiệt độ slurry thực tế tại máy theo D20 (cần xác nhận: tank 17.0 °C ghi "VB" có áp dụng V1 không; RO mixing 23.5 ± 0.5 °C). **Không tự đặt.**
- **Bù nước theo khối lượng:** cân bình trước xử lý (m0); sau mỗi khoảng thời gian cân lại, thêm nước DI (cùng loại dùng pha slurry) đến m0, khuấy đều. Xác nhận bằng **% solid** (sấy) trước/sau: chênh lệch so với A0 phải nằm trong sai số đo (từ MSA).
- **Thời gian/năng lượng xử lý:** quy đổi từ máy sang lab theo **năng lượng trên thể tích** (J/L) và **thời gian lưu** của slurry trong vùng sóng ở máy (§2.5). Nếu không quy đổi được, lab chỉ cho kết quả định tính.

### 2.4 Phép đo và đánh giá
| Thời điểm | 0 | trong xử lý (log liên tục T) | cuối xử lý | sau xử lý + lưu (cùng mốc S1 §8.6, đến 48 h) |
|---|---|---|---|---|
| T (°C) | ● | ● | ● | ● |
| Khối lượng, % solid | ● | (cân mỗi khoảng) | ● | ● |
| pH, conductivity | ● | | ● | ● |
| PSD (DLS) + **LPC > 0.5 / > 1 µm** | ● | | ● | ● (để xem aggregate có tái hình thành không) |
| Turbidity, viscosity | ● | | ● | ● |
| Filterability 0.1 µm (và 0.04 µm nếu có) | ● | | ● | |
| ICP Fe, Ni, Cr, Ti (+ vật liệu đầu dò) | ● | | ● | |
| Silica hòa tan | ● | | ● | |

- **Lặp lại:** ≥ 3 lần xử lý độc lập/arm; thứ tự arm ngẫu nhiên; A0 chạy mỗi ngày.
- **Phân tích:** mixed model `Y ~ Arm × Time + (1|Run) + (1|Day)`; Dunnett so với A0.
  - Hiệu ứng dispersion = A1 − A0.
  - Hiệu ứng nhiệt = A3 − A0.
  - Kiểm tra cộng tính: A2 ≈ A1 + A3 − A0.
- **Đi tiếp lên máy** khi:
  - A1 cải thiện LPC/PSD so với A0 có ý nghĩa và **kéo dài** đến mốc lưu phù hợp thời gian tuần hoàn;
  - không tăng kim loại;
  - filterability không xấu hơn.
  - Machine test sau đó dùng paired MC/crossover (S1 Part 10), có kiểm soát nhiệt độ slurry, phân tầng pad life, và Session 01 tính bù P-time.

### 2.5 Thông tin thiết bị cần (trước khi chạy)
| # | Thông tin | Dùng để |
|---|---|---|
| 1 | Model/nhà sản xuất thiết bị ultrasonic D13 | Tra spec |
| 2 | Ý nghĩa "3 / 6 / 9" (mV, V, % công suất, nấc?) và quan hệ với **công suất điện/âm (W)** | Quy đổi về đại lượng vật lý |
| 3 | **Tần số (kHz)** | Cavitation phụ thuộc tần số |
| 4 | Kiểu: bể (bath), đầu dò (probe/horn) hay inline flow cell | Mật độ năng lượng |
| 5 | Vị trí lắp: tank slurry hay đường ống; thể tích vùng chịu sóng | J/L, thời gian lưu |
| 6 | Chế độ: liên tục hay ngắt quãng; thời gian bật mỗi batch | Liều năng lượng |
| 7 | Vật liệu đầu dò/bể tiếp xúc slurry | Chọn kim loại cần ICP |
| 8 | Có làm mát không; nhiệt độ slurry trong D13 đo ở đâu | Diễn giải 25 → 31 °C |
| 9 | Số batch / pad life / slurry life mỗi điều kiện trong D13; cột nhiệt độ ứng với Ref/Test nào | Đánh giá cỡ mẫu |
| 10 | Item thực tế của D13 (HPG1 hay GD7S?) | Chuyển giao kết quả (Round 1 §9.4) |

---

## 3. PR theo slurry life — dữ liệu sẵn có cho HPG1 (đầu vào cho Session 01)

### 3.1 Số liệu có nguồn [CF]
| Nguồn | Nội dung | Item / process | Ghi chú |
|---|---|---|---|
| **D20** | P-time ("Time mài gốc", tất cả pad life): slurry 1: **6.5 min**; 2–6: **6**; 7–11: **6.5**; 12–19: **7**; 20–24: **7.5**; 25–30: **8**; trung bình **7.02** | **FP HPG1** (Ref) | Là **thời gian được đặt** để đạt target SR, không phải PR đo |
| D21 | Bảng P-time "Mass HPG1" 3 cột (đọc được "Pad life ≤ 20h", "> 20h", cột thứ 3 không rõ); trung bình 6.95 / 6.47 / 5.5 min | FP HPG1 | Gán cột chưa rõ → **không dùng** cho tới khi xác nhận |
| `02` §3.2 | ExDO ổn định đến slurry #20 rồi giảm nhanh; SR giảm theo slurry life | FP HPG1 (W37) | Không có số SR theo bin trong repo |
| `02` §3.8 | Refresh slurry mới sau batch #15 (4.5 L): SR +3.9% / +5.5%; PR +4.1% | FP HPG1, 1 MC | Hiệu ứng "làm mới" slurry |
| `02` §3.6 | Weight 650 → 600 kg (slurry 1): SR −6.1% (small test); −6.6% / −7.6% (10 MC); PR −6.7% / −7.6% | FP HPG1 | Hai báo cáo cho hai số khác nhau |
| `02` §3.5 | SR slurry #1 cao hơn target 14.9% (điều kiện tại thời điểm báo cáo) | FP HPG1 | Không chắc còn đúng với Ref D20 |
| D18 / D13 | Prate +5.1~8.6% (circulation) / +8.75~10.95% (ultrasonic) | FP; **item chưa xác nhận** | Chưa dùng cho HPG1 khi chưa biết item |

### 3.2 Chỉ số PR tương đối **suy ra** từ D20 (không phải dữ liệu đo)
> ✅ **Hiệu lực lại theo §8** ("Time mài gốc" = chỉ code 50): bảng dưới là PR_rel tính trên thời gian code 50.
**Điều kiện để chỉ số hợp lệ (đều chưa xác nhận):**
- (a) SR thực tế ở mọi bin bằng target;
- (b) "Time mài gốc" là thời gian của phần polish quyết định removal;
- (c) phần thời gian cố định của các step khác không đổi.

Khi đó PR_rel(bin) = P-time(bin ref) / P-time(bin).

| Bin slurry life | P-time D20 (min) | PR_rel (ref = bin 2–6) | PR_rel (ref = slurry 1) |
|---|---|---|---|
| 1 | 6.5 | 0.923 | 1.000 |
| 2–6 | 6.0 | 1.000 | 1.083 |
| 7–11 | 6.5 | 0.923 | 1.000 |
| 12–19 | 7.0 | 0.857 | 0.929 |
| 20–24 | 7.5 | 0.800 | 0.867 |
| 25–30 | 8.0 | 0.750 | 0.813 |

**Diễn giải và hạn chế:**
1. Đây chỉ là phép chia số liệu D20, **không phải PR đo**. W37 cho thấy SR **giảm** cuối life ⇒ P-time hiện tại chưa bù đủ ⇒ PR thực ở bin 20–30 có thể **thấp hơn** chỉ số trên [SH].
2. Slurry 1 có điều kiện riêng (off cooling, nhiệt độ plate trước slurry #1 23.5 °C) ⇒ dùng bin 2–6 làm tham chiếu hợp lý hơn.
3. Nếu "Time mài gốc" gồm cả step cố định (code 32 2:00 ở 650 kg trong D20), tỷ lệ suy giảm PR của **phần code 50** sẽ lớn hơn bảng trên. Cần Session 01 xác nhận P-time gồm những step nào.

### 3.3 Dữ liệu cần để thay bảng suy ra bằng PR đo
| Trường | Độ phân giải | Ghi chú |
|---|---|---|
| SR (µm) mỗi batch, phương pháp đo SR (`02` §2.1 còn thiếu) | batch | Để tính PR = SR / thời gian polish chính |
| P-time thực tế từng step (code 50 biến thiên; code 32; step cố định) | batch | Tách thời gian chính |
| Slurry life #, pad life (h), MC, weight, speed (15/11 hay 15/8) | batch | Covariate; phân tầng pad < 40 / > 40 h |
| Nhiệt độ plate/slurry | batch | Covariate |
| Đánh dấu batch có can thiệp (refresh, circulation, test) | batch | Loại hoặc mô hình hóa |

Mô hình đề xuất: `PR ~ s(slurry_life) + pad_stratum + (1|MC)`, cho ra **PR(bin) có khoảng tin cậy**. Session 01 dùng PR(bin) để tính P-time code 50 giữ FPSR 0.70–0.85 µm.

---

## 4. Trạng thái các idea (HPG1)
| Mã | Ưu tiên (Master đề xuất) | Trạng thái Round 2 |
|---|---|---|
| R1 | P1 | Protocol §1. Chờ: TDS PC2508C-X3; thiết bị lab (ICP, IC, DLS/LPC, SEM-EDX, XRD); MC được chỉ định |
| R2 | P1 (lab) | Protocol §2. Chờ: thông tin thiết bị §2.5; T_ref |
| R3 (SO4 → NO3) | P2 | Gate: R1 xác nhận Ba+S; đọc D15–D17; EHS cho NaNO3/HNO3. Patent D14 đã xác minh: tiêu chí "muối với ion eluted dễ tan" chỉ thỏa với nitrate khi glass có Ba (Round 1 §3) |
| R4 (Si(OH)4) | P3 cho HPG1 | Silica hòa tan vẫn đo trong R1 (aliquot B), chi phí thấp |
| R5 (circulation × additive) | P3 | Sau R1–R2 |

## 5. Cross-topic → Session 01 (qua Master)
1. Bảng §3.2 là đầu vào **tạm**. Cần xác nhận "Time mài gốc" của D20 gồm những step nào (chỉ code 50, hay code 50 + code 32 + step cố định).
2. R1 lấy mẫu slurry tại máy làm giảm thể tích tuần hoàn. Cần thống nhất MC, quy trình lấy mẫu, và đánh dấu batch trong dữ liệu ExDO/SR.
3. Đề nghị Session 01 khi gom raw data HPG1 (P1-1, P1-3) lấy kèm các trường §3.3, để hai session dùng chung một bộ dữ liệu.

## 6. Cần người dùng / Master
1. TDS/SDS **PC2508C-X3** (có chứa S/sulfonate không? Mw, active %).
2. Thiết bị lab sẵn có: ICP, IC (SO4), DLS, LPC, SEM-EDX, XRD, máy ly tâm, ultrafiltration; SOP lượng mẫu tối thiểu.
3. Thông tin ultrasonic §2.5 (10 mục).
4. T_ref slurry: tank 17.0 °C "VB" có áp dụng cho V1 HPG1 không?
5. Thành phần glass HPG1 (và một item không chứa Ba, nếu có) để thiết kế đối chứng C3.
6. Raw data SR/P-time theo batch HPG1 (§3.3).

---

## 7. Addendum — Tính lại PR theo slurry life (người dùng xác nhận "Time mài gốc" = toàn bộ program)
> ⚠️ **SUPERSEDED bởi §8.** Người dùng đã đính chính: "Time mài gốc" = **chỉ code 50**. Các kịch bản A/C dưới đây không còn hiệu lực.

### 7.1 Dữ kiện [CF]
- "Time mài gốc" (P-time D20 theo slurry life, trung bình 7.02 min) = **thời gian của toàn bộ program**, không chỉ code 50 (người dùng xác nhận qua Master, 2026-12-17).
  - Kiểm tra chéo: trung bình có trọng số theo số batch của mỗi bin = (6.5×1 + 6×5 + 6.5×5 + 7×8 + 7.5×5 + 8×6)/30 = 210.5/30 = **7.02 min**, khớp với D20.
- Các step cố định trong program D20 (§2 của `HPG1_Ref_Condition.md`):

| Step | M code | Time | Load (kg) | Speed Low/Up |
|---|---|---|---|---|
| 01 | 08 | 0:10 | 100 | 0/0 (Revo/Rota 2/−3) |
| 02 | 10 | 0:01 | 100 | 0/0 |
| 03 | 03 | 0:10 | 100 | 15/8 |
| 04 | 00 | 0:10 | 650 | 15/11 (P7) / 15/8 (P8) |
| 06 | 32 | 2:00 | 650 | 15/11 / 15/8 |
| 07 | 09 | 0:10 | 170 | 15/11 / 15/8 |
| 08 | 11 | 0:04 | 100 | 8/10 |
| 09–11 | 05/55/30 | 0:04 tổng | 100 | 0/0 |

- Tổng thời gian cố định = 169 s = **2.82 min**, trong đó ở **650 kg** = 130 s = **2.17 min** (step 04 + code 32).
- Thời gian code 50 suy ra: t50 = P-time − 2.82 min ⇒ 3.68 / 3.18 / 3.68 / 4.18 / 4.68 / 5.18 min cho các bin 1 / 2–6 / 7–11 / 12–19 / 20–24 / 25–30.

### 7.2 Mô hình và kịch bản (ước lượng, không phải số đo)
Giả định chung: SR mỗi batch = target 0.8 µm (W37 cho thấy cuối life **không** đạt ⇒ mọi kịch bản đều **đánh giá thấp** mức suy giảm ở bin cuối [SH]). Tham chiếu = bin 2–6.

| Kịch bản | Giả định về removal ở step cố định | Công thức PR_rel(bin) |
|---|---|---|
| **A** | Removal của step cố định **không đổi theo bin** (hoặc ≈ 0). Toàn bộ thay đổi nằm ở code 50 | t50(ref) / t50(bin) |
| **C** | PR suy giảm **đồng đều** ở mọi step tải 650 kg. Step tải thấp (100/170 kg) và step 0 rpm không đóng góp | (t50 + 2.17)(ref) / (t50 + 2.17)(bin) |
| B | Mọi giây của program (kể cả 0 rpm) có hiệu quả như nhau | P-time(ref) / P-time(bin) – kém thực tế, chỉ để tham chiếu |

| Bin slurry life | P-time (min) | t50 suy ra (min) | PR_rel A | PR_rel C | PR_rel B (tham chiếu) | **Dải ước lượng (A–C)** |
|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.68 | 0.86 | 0.92 | 0.92 | 0.86–0.92 |
| 2–6 | 6.0 | 3.18 | 1.00 | 1.00 | 1.00 | 1.00 (ref) |
| 7–11 | 6.5 | 3.68 | 0.86 | 0.92 | 0.92 | 0.86–0.92 |
| 12–19 | 7.0 | 4.18 | 0.76 | 0.84 | 0.86 | 0.76–0.84 |
| 20–24 | 7.5 | 4.68 | 0.68 | 0.78 | 0.80 | 0.68–0.78 |
| 25–30 | 8.0 | 5.18 | 0.61 | 0.73 | 0.75 | 0.61–0.73 |

**Diễn giải:**
1. Đây là **ước lượng theo giả định**, không phải dữ liệu. PR giảm ở bin 25–30 so với bin 2–6 nằm trong khoảng **~27–39%** tùy kịch bản. Thêm vào đó, SR thực tế cuối life thấp hơn target (W37), nên PR thực có thể còn thấp hơn [SH].
2. Kịch bản A ứng với cách Session 01 tính bù code 50 khi coi removal của step cố định là hằng số. Kịch bản C hợp lý hơn về vật lý: cùng slurry suy giảm thì PR của code 32 cũng giảm. Không chọn được giữa A và C khi chưa có removal từng step.
3. Bin 1 có điều kiện riêng (slurry mới, off cooling; `01` §2.3) ⇒ PR_rel < 1 ở bin 1 không nhất thiết là suy giảm slurry.
4. Công thức để Session 01 tính bù khi có số đo: t50(bin) = [SR_target − R_fixed(bin)] / PR50(bin), với R_fixed(bin) = removal của các step cố định ở bin đó.

### 7.3 Dữ liệu cần để thay ước lượng bằng số đo
- **SR theo batch** (đã nêu §3.3), kèm thời gian code 50 thực tế theo batch.
- **Removal của step cố định:** chạy program chỉ gồm step cố định (không có code 50) trên disk đánh dấu ở 2 mốc slurry life (đầu và cuối). Hoặc dùng dữ liệu simulation có sẵn nếu có (ví dụ `Data Simulation Test.xlsx`, `02` §1, chưa đọc).
- Đây là test thuộc phạm vi program ⇒ **chuyển Session 01**. Session 02 không đề xuất chạy.

### 7.4 Ghi chú về deck v20
- Người dùng xác nhận **H10-GG597B (deck `RS-F New Polishing program v20`) KHÔNG phải HPG1**.
- ⇒ Mọi dữ liệu, defect (Z-channel, scratch HLAO) và Cond 1–4 trong deck v20 **không phải bằng chứng cho HPG1**.
- Trong tài liệu Session 1/02, deck v20 chỉ được nhắc ở:
  - S1 Rank 5 (nonionic polymer, "liên quan OSA/Z-channel HLAO");
  - bảng taxonomy Round 1 §9.3.
- Cả hai chỗ chỉ là liên hệ chủ đề, không dùng số liệu. Đối với HPG1, Rank 5 giữ nguyên ưu tiên thấp, và **liên hệ với v20 không được dùng làm lý do ưu tiên**.

---

## 8. Addendum — Đính chính "Time mài gốc" và dữ liệu P.rate thực tế (HPG1)

### 8.1 Đính chính [CF – người dùng xác nhận qua Master, 2026-12-17]
- "Time mài gốc" của HPG1 = **chỉ thời gian M code 50**, không phải toàn bộ program. §7 bị thay thế (superseded).
- D20: tổng program = code 50 + 2:49; thời gian ở 650 kg = code 50 + 2:10.
- PR_rel suy ra từ bảng P-time D20 [Hypothesis, chưa có SR đo]:
  - tính trên thời gian code 50 (S02, §3.2): 0.92 / 1.00 / 0.92 / 0.86 / 0.80 / 0.75;
  - tính trên thời gian ở 650 kg (S01): 0.94 / 1.00 / 0.94 / 0.89 / 0.84 / 0.80.
  - Dải hợp lý nằm giữa hai cách tính, tùy phần removal của các step cố định 650 kg.

### 8.2 Ref hiện hành (ảnh người dùng gửi, qua Master) [CF]
Bảng code 50 (min) theo pad life × slurry life:

| Pad life | Slurry 1 | 2–6 | 7–11 | 12–19 | 20–24 | 25–30 |
|---|---|---|---|---|---|---|
| ≤ 20 h | 4.5 | 6 | 6.5 | 7 | 7.5 | 8 |
| 20–40 h | 4.5 | 5.5 | 6 | 6.5 | 7 | 7.5 |
| > 40 h | 4.5 | 6.5 | 7 | 7.5 | 8 | 8.5 |

- Program P1/P2 step 03–07 = 15/11; P3 = 15/8; step 08 = 8/10.
- Slurry 1 hiện là **4.5 min**, khác D20 (6.5 min). Ref đã thay đổi so với D20 ở điểm này.

### 8.3 P.rate thực tế (Master trích từ raw `Sum_HPG1_V7.xlsm`, sheet P.rate, nhóm Ref) [CF – 1 MC, chưa kiểm định]
- P.rate = SR / "Polishing time" (≈ thời gian code 50). MC 2PL-254, 2026-07-01 → 2026-11-13. Chuẩn hóa về bin 2–6.
- **Raw data không có trong repo** (repo public; không commit raw).

| Pad life | Slurry 1 | 2–6 | 7–11 | 12–19 | 20–24 | 25–30 |
|---|---|---|---|---|---|---|
| ≤ 20 h | 1.15 | 1 | 0.88 | 0.83 | 0.78 | 0.74 |
| 20–40 h | 1.17 | 1 | 0.90 | 0.82 | 0.80 | 0.71 |
| > 40 h | 1.22 | 1 | 0.93 | 0.87 | 0.83 | 0.74 |

- **Giới hạn:** 1 MC; SR độ phân giải 0.1 µm (≈ 12% của target 0.8 µm); đếm theo slip; chưa có khoảng tin cậy.

### 8.4 So sánh PR thực tế với mức bù của bảng code 50 (phép chia trên số liệu §8.2–8.3; không phải số liệu mới)
Nếu bảng code 50 bù **đúng** sự suy giảm PR để giữ SR không đổi, thì PR_rel "cần" = t50(2–6) / t50(bin). Tỷ số **thực tế/cần** < 1 nghĩa là bù thiếu (SR thấp hơn bin 2–6); > 1 nghĩa là bù dư.

| Pad life | | Slurry 1 | 7–11 | 12–19 | 20–24 | 25–30 |
|---|---|---|---|---|---|---|
| ≤ 20 h | PR_rel cần | 1.33 | 0.92 | 0.86 | 0.80 | 0.75 |
| | thực tế/cần | **0.86** | 0.95 | 0.97 | 0.98 | 0.99 |
| 20–40 h | PR_rel cần | 1.22 | 0.92 | 0.85 | 0.79 | 0.73 |
| | thực tế/cần | **0.96** | 0.98 | 0.97 | 1.02 | 0.97 |
| > 40 h | PR_rel cần | 1.44 | 0.93 | 0.87 | 0.81 | 0.76 |
| | thực tế/cần | **0.85** | 1.00 | 1.00 | 1.02 | 0.97 |

**Diễn giải (1 MC, độ phân giải SR thô ⇒ mức [SH]):**
1. **PR của HPG1 giảm ~26–29% từ bin 2–6 đến bin 25–30** ở cả ba tier pad life. Đây là dữ liệu đo đầu tiên cho HPG1 về suy giảm PR theo slurry life. Nó trùng khoảng với PR_rel suy ra từ P-time (0.75–0.80).
2. Ở slurry 7–30, bảng code 50 hiện hành **bù gần đủ** (thực tế/cần ≈ 0.95–1.02). SR được giữ gần mức bin 2–6 chính là nhờ **kéo dài thời gian khoảng 33%** (6 → 8 min).
   - ⇒ Mục tiêu additive cho HPG1 cần được phát biểu lại: **phục hồi PR cuối life để giảm thời gian bù (capacity)** và **ổn định chất lượng** (ExDO, AOI). Không chỉ để "giữ SR" nữa.
3. Hệ quả cho cơ chế ExDO (chuyển Session 01): nếu SR cuối life được bù gần đủ mà ExDO vẫn giảm sau slurry #20 (W37), thì ExDO cuối life **không chỉ do FPSR**. Có thể có hiệu ứng "shape" từ trạng thái slurry/pad (ví dụ pad clogging làm thay đổi phân bố áp lực) [SH]. Điều này phù hợp với việc refresh @#15 cải thiện ExDO variation (`02` §3.8).
   - Lưu ý: dữ liệu W37 thuộc giai đoạn trước, khi Ref còn khác (slurry 1 = 6.5 min). Cần kiểm tra lại ExDO theo life trên giai đoạn 07–11/2026.
4. **Slurry 1:** PR cao hơn bin 2–6 (1.15–1.22), nhưng thấp hơn mức cần cho 4.5 min (1.22–1.44) ⇒ SR slurry 1 có thể thấp hơn bin 2–6 khoảng 4–15% [SH]. Đây là hướng giảm SR ở slurry 1 có chủ đích (Phase 1 ExDO, `02` §3.4–3.6).
5. Tier 20–40 h có code 50 ngắn hơn tier ≤ 20 h ở mọi bin, nhưng PR_rel gần giống ⇒ PR tuyệt đối có thể khác giữa các tier. Cần PR tuyệt đối (không chuẩn hóa) để biết.

### 8.5 Cập nhật cho R1/R2
- **R1:** các điểm lấy mẫu #1, 5, 10, 15, 20, 25, 30 khớp với các bin có PR giảm. Ghép marker R1 với P.rate theo batch của **cùng MC** (ưu tiên 2PL-254 nếu được chỉ định, để có lịch sử P.rate).
- **R2/R5 và mọi slurry treatment:** đánh giá theo **PR tuyệt đối theo bin** và **tổng thời gian code 50 trên một slurry life** (capacity), phân tầng theo 3 tier pad life của Ref hiện hành.
- **Dữ liệu cần thêm:** P.rate của ≥ 2 MC khác (để có biến động giữa MC); SR với độ phân giải cao hơn 0.1 µm nếu có; ExDO theo slurry life cùng giai đoạn 07–11/2026.

### 8.6 Lưu ý về repo
- Repo `ducva1209/hoya` hiện **public** (kiểm tra qua GitHub API ngày 2026-12-17). Theo yêu cầu của Master, Session 02 **không push** thêm cho đến khi người dùng quyết định visibility.
- Cập nhật: người dùng cho phép push kết quả tổng hợp lên repo public (2026-12-17). Không commit raw file, worker ID hay dữ liệu cấp slip.

### 8.7 Ghi chú bổ sung
- Người dùng xác nhận qua Master (2026-12-17): các mốc 3.5 / 4.5 / 5.5 min trong `02` §3.4 là **thời gian code 50**.
- ⇒ Các so sánh weight/time của Phase 1 (slurry #1) dùng cùng hệ thời gian với bảng code 50 ở §8.2. Ví dụ: hướng 2 (4.5 → 3.5 min) là giảm code 50 khoảng 22% [CF – phép chia số liệu `02`].

---

## 9. Addendum — Phát biểu lại mục tiêu additive HPG1 sau kết quả W50 của Session 01

### 9.1 Dữ kiện mới (S01, qua Master; S01 gắn nhãn [Hypothesis]; báo cáo S01 chưa push)
- **12 MC, 650 → 600 kg:**
  - FPSR −0.034 µm [−0.050; −0.017];
  - ExDO +0.43 nm [−0.20; +1.06], không có ý nghĩa thống kê.
  - Ở mức disk, ExDO gần như không đổi theo FPSR (độ dốc +0.5 nm/µm).
- **Phase 3 (4 MC, pad < 50 h), slurry #20–30, thêm 1.5 min code 50:**
  - FPSR 0.861 → 1.005 µm, nhưng ExDO vẫn **giảm** 14.18 → 10.43 nm;
  - NG LSL 1.34 → 3.66%;
  - cùng kỳ, các MC khác có ExDO 12.33 nm.
  - ⇒ Thêm thời gian **không** chữa được ski-jump cuối life. ExDO cuối life có thành phần **shape** không đi qua FPSR.
- Phù hợp với §8.4 (3): bảng code 50 đã bù gần đủ SR, nhưng ExDO vẫn giảm sau #20.

### 9.2 Mục tiêu additive HPG1 (phát biểu lại, đề xuất; program khóa ở Ref §8.2)
| # | Biến đầu ra | Vai trò | Cơ sở |
|---|---|---|---|
| Y1 | **ExDO ở slurry #20–30**: trung bình, Std, **NG LSL (ski-jump)**; phân tầng theo pad life | **Mục tiêu chính** (superiority) | Program không sửa được (S01 Phase 3); slurry là factor chính trong simulation W37 (`02` §3.3) |
| Y2 | **PR tuyệt đối theo bin** và **tổng thời gian code 50 trên một life** | Mục tiêu chính thứ hai (capacity) | PR giảm ~26–29% (§8.3), được bù bằng +33% thời gian |
| Y3 | AOI map risky, OSA, NW/MW, Ra/Rq, HMS/SectorMax OD | Non-inferiority (hoặc cải thiện) | D13, D18; taxonomy Round 1 §9.3 |
| Y4 | ExDO ở slurry #1–19 | Non-inferiority | Không làm xấu phần đầu life |
| Y5 | LPC, pH drift, filterability 0.1 / 0.04 µm | Điều kiện kèm | S1 §9.5 |

Margin Go/No-Go do PE manager chốt (S1 §10.5). Session 02 không đặt số.

### 9.3 Cơ chế slurry-side khả dĩ gây "shape" cuối life — giả thuyết có nguồn
> Phần "pad/áp lực → edge profile" thuộc Session 01. Session 02 chỉ nêu phía slurry làm thay đổi trạng thái pad hoặc môi trường tiếp xúc.

| ID | Giả thuyết | Chuỗi cơ chế | Nguồn hỗ trợ | Mức | Cách phân biệt |
|---|---|---|---|---|---|
| SH-1 | **Pad clogging do pha rắn tích lũy** (BaSO4 và/hoặc silica aggregate) | Ba/Ca/Mg leach + SO4 (Na2SO4, H2SO4 refill) → kết tủa, và/hoặc aggregate 0.1–1 µm → kẹt pore pad → bề mặt/độ nén pad đổi theo life → phân bố áp lực gần mép đổi (phần sau: S01) | W37 (`02` §3.9, giả thuyết HOYA); D14 Summary (acid-side elution → gel; patent, không có data); D18 (filter 0.1 µm cải thiện, 1–2 MC); L7 (cation đa hóa trị mất ổn định silica, (B)) | [SH] | R1: Ba+S/aggregate trong cặn và trên pad (C5) theo life; SEM pad đầu/cuối life |
| SH-2 | **Trạng thái slurry quyết định, pad thứ yếu**, đảo ngược được bằng slurry mới | Nếu nguyên nhân nằm trong slurry, thay slurry mới thì ExDO hồi phục | W37 simulation: slurry mới không dressing so với slurry cũ có clean/dressing → "slurry là factor chính" (`02` §3.3); refresh @#15 → ExDO variation tốt hơn, "solved ExDO drop at end-of-life" (`02` §3.8, 1 MC) | Hiện tượng: [CF – báo cáo HOYA, n nhỏ]; cơ chế: [SH] | R6 (§9.4) |
| SH-3 | **Hóa học dung dịch thay đổi theo life** (pH drift, ionic strength) làm removal **không đồng đều theo bán kính** | Slurry đi từ lỗ cấp ra mép; tiêu thụ H⁺ và ion tích lũy tăng theo removal tích lũy, trong khi refill cố định 5 mL/batch (D20) | Chỉ suy luận cơ chế; không có dữ liệu pH theo life | [SH yếu] | pH/conductivity theo life (R1 aliquot A) ghép với ExDO |
| SH-4 | **Màng slurry/ma sát thay đổi** theo life | Hạt lớn/debris/viscosity đổi độ dày màng slurry ở mép | D11 (giả thuyết màng mỏng → dính joban; GD7S); D13/D18 ghi viscosity Δ ⇒ ít ủng hộ | [SH yếu] | Viscosity/LPC theo life (R1); log torque máy nếu có |

**Nhận định:** SH-1 và SH-2 có hỗ trợ trực tiếp nhất. SH-2 là **điều kiện cần** để additive có ý nghĩa với Y1: nếu ski-jump cuối life chỉ do pad tích lũy và không đảo ngược được, hướng xử lý là dressing/pad (S01), không phải additive.

### 9.4 Thí nghiệm phân biệt (khung; không có thông số mới)
- **R6 – Slurry swap tại #20 (Data-backed, P1, cần giờ máy, phối hợp S01):**
  - Cùng MC, cùng pad (pad < 50 h, khớp Phase 3), khi đến slurry #20:
    - nhánh A: tiếp tục slurry cũ đến #30;
    - nhánh B: thay slurry mới (đúng công thức Ref, có PC2508C-X3), chạy bảng code 50 Ref theo đúng số batch.
  - Crossover giữa MC. Đo Y1, Y2 và lấy mẫu R1.
  - B hồi phục ExDO → SH-2 đúng → mục tiêu additive cho Y1 hợp lệ.
  - Đây là mở rộng có kiểm soát của refresh @#15 (`02` §3.8, 1 MC). Chỉ dùng thao tác đã chạy (thay slurry mới).
- **R1** (§1) cung cấp dấu hiệu cơ chế cho SH-1, SH-3, SH-4 tại #20–30.
- **Gate:** chỉ chuyển sang lab screening additive cho Y1 khi R6 hoặc R1 cho thấy thành phần slurry-side đảo ngược được.

### 9.5 Cross-topic → Session 01
1. R6 cần giờ máy và trùng vùng với Phase 3 của S01 → đề nghị xếp lịch chung, không chạy song song trên cùng MC.
2. Đề nghị S01 cung cấp ExDO theo bin slurry life của **cùng MC 2PL-254** (giai đoạn P.rate §8.3), để ghép PR và ExDO.
3. Phần "pad state → áp lực → edge" của SH-1 thuộc S01. S02 chỉ cung cấp bằng chứng pha rắn/pad clogging (R1, C5).
