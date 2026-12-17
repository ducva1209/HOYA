# Round 1 — Additive Slurry FP (Session 02 theo KB; branch `claude/session1-additive`)

> Ngày: 2026-12-17. Phạm vi: D13 (ultrasonic), D14 (patent US 8,349,042 B2), D18 (circulation/filtration), liên kết với `S1_Additive_SiO2_FP_Slurry.md`, `01_…`, `02_…`.
> Nguồn dữ liệu D13/D14/D18: `docs/kb/Drive_1RSz_Document_Digest.md` (Master, commit 27876d5). Tôi **không** truy cập trực tiếp file gốc; mọi số liệu dưới đây trích từ digest.
> Chỉ hệ SiO2. Polishing program khóa. Không đặt nồng độ tùy ý.
> Nhãn nhận định: **[CF]** CONFIRMED FINDING · **[SH]** SCIENTIFICALLY SUPPORTED HYPOTHESIS · **[EV]** EXPERIMENTAL VALIDATION REQUIRED.
> Nhãn research idea (theo KB Master): **Data-backed / Hypothesis / New idea**.

---

## 0. Executive summary
1. **D13 và D18 cho cùng hướng [CF – báo cáo HOYA, n nhỏ]:** can thiệp vào trạng thái hạt slurry làm Prate tăng khoảng 5–11%, AOI map risky/OSA cải thiện, DO/ExDO giữ Δ. Hai can thiệp là ultrasonic (D13) và tuần hoàn liên tục qua filter 0.1 µm (D18). Kết quả này cùng chiều với slurry refresh @#15 (SR +3.9–5.5%, `02` §3.8).
2. **Cả hai test đều có confounding chưa tách được:**
   - D13: nhiệt độ slurry tăng (25 → 31 °C) và nước bốc hơi ("slurry dry") đi cùng mức ultrasonic.
   - D18: hiệu ứng nhỏ đi khi mở rộng 1 MC → 2 MC (Prate +8.6% → +5.1%).
   - Cả hai test chỉ có 1–2 MC, không có thống kê ⇒ mức tin cậy thấp **[EV]**.
3. **Chưa phân biệt được hai cơ chế suy giảm slurry theo life:**
   - (a) silica aggregation hoặc hạt cứng (giả thuyết của D13/D18);
   - (b) ion leach → BaSO4 → pad clogging (giả thuyết W37).
   - Filter 0.1 µm và refresh đều loại được cả hai loại hạt, nên các test hiện có không phân biệt được (a) và (b) **[SH]**.
4. **D14 đã xác minh bản gốc (§3)**. Các điểm OCR trong digest có sai lệch:
   - NaNO3/Na2SO4 **không nằm trong claim** được cấp; claim chỉ bảo hộ polyamine + acid ở pH ≥ 8.
   - Claim 6 là ζ glass "−90 mV **or more**", không phải "≤ −90 mV".
   - Patent mô tả vấn đề *slurry silica acid + glass chứa kiềm thổ → elution → gel hóa*, trùng điều kiện HOYA. Đây là hỗ trợ (A, patent, không có data) cho giả thuyết W37 **[SH]**.
   - Lợi ích RR của muối chỉ có dữ liệu ở pH 9–10, không chuyển được sang pH 2.
   - Với HPG1 có Ba, chỉ nitrate thỏa tiêu chí "muối với ion eluted dễ tan" của chính patent ⇒ lý do cho SO4 → NO3 vẫn là tránh BaSO4 **[SH]**.
5. Đề xuất 5 research idea (§5). Ưu tiên cao nhất:
   - **R1**: thí nghiệm phân biệt cơ chế bằng SEM/EDX filter cake cộng ICP/PSD theo slurry life. Dùng mẫu thu từ hệ circulation 0.1 µm đang chạy, không tốn thêm giờ máy.
   - **R2**: lặp lại ultrasonic có kiểm soát nhiệt độ và solid %.

---

## 1. D13 — Ultrasonic trong slurry (W51 FP, 18-Dec-2024)

### 1.1 Dữ kiện (trích digest) [CF – báo cáo HOYA]
| Hạng mục | Nội dung |
|---|---|
| Vấn đề | AOI map risky (whole/half surface; micro pit sâu ~6.3 nm, rộng ~0.57 µm; tiny scratch) tăng theo slurry life và pad life |
| Giả thuyết của báo cáo | Hard particle do aggregation/sedimentation; particle size tăng theo slurry life và thời gian lưu. Slide phụ: Si(OH)4 từ phôi kết hợp trong môi trường acid → hạt lớn kẹt lỗ pad |
| Thiết kế | 1 MC; mức ultrasonic 3 / 6 / 9 (slide ghi **mV**, bảng nhiệt độ ghi **V**) |
| Nhiệt độ slurry | 25 / 25 / 27 / 31 °C (thứ tự theo digest; cần xác nhận cột nào là Ref, Test 1, 2, 3) |
| Mức 9 | "slurry dry" |
| pH / viscosity / conductivity | Δ |
| Particle size | Nhỏ hơn, phân tán tốt hơn (Test 2, 3) |
| Prate / SR | Test 2: +8.75% / +5.7%; Test 3: +10.95% / +9.09% |
| SS0 | O (Test 2) |
| AOI map risky | O (Test 2), **X (Test 3)** |
| Đề xuất của báo cáo | Big test với Test 2 (mức 6) |

### 1.2 Đánh giá
| # | Nhận định | Nhãn |
|---|---|---|
| 1 | **Đơn vị không nhất quán (mV vs V).** Đây chỉ là mức cài đặt (setting) của thiết bị, không phải năng lượng đưa vào slurry. Báo cáo cần ghi lại theo đại lượng vật lý: công suất (W), tần số (kHz), mật độ năng lượng (W/L hoặc J/L), thời gian lưu của slurry trong vùng sóng, vị trí lắp đặt (tank hay đường ống). Trước khi có thông tin này, nên gọi là "mức 3/6/9 (đơn vị chưa xác định)". Không so sánh được với tài liệu ngoài hoặc thiết bị khác | [CF] về sự không nhất quán; thông số vật lý: [EV] |
| 2 | **Confounding nhiệt độ:** nhiệt độ tăng cùng mức ultrasonic (tối đa +6 °C). Trong glass polishing, phần chemical của removal (hydrat hóa, hòa tan bề mặt glass) phụ thuộc nhiệt độ. Vì vậy một phần Prate +9–11% có thể đến từ nhiệt, không phải từ dispersion | [SH] (cơ chế chung của chemical–mechanical polishing); mức đóng góp: [EV] |
| 3 | **Confounding nồng độ:** "slurry dry" ở mức 9 cho thấy nước bốc hơi → % solid tăng → Prate tăng. Báo cáo không ghi solid % hoặc khối lượng slurry trước/sau | [SH]; [EV] |
| 4 | **Kết quả không đơn điệu:** AOI tốt ở mức 6 nhưng xấu ở mức 9. Phù hợp với ít nhất hai cơ chế: (i) cavitation quá mạnh tạo mảnh vỡ hoặc ăn mòn bề mặt thiết bị; (ii) nhiệt và bốc hơi làm tăng aggregation hoặc tạo cặn khô. Chưa đủ dữ liệu để chọn | [SH]/[EV] |
| 5 | Particle size nhỏ đi nhưng Prate tăng. Điều này **không mâu thuẫn** với S1 §5.E Q2 (phá aggregate mềm có thể làm giảm RR), vì nếu aggregate là hạt cứng kẹt pore, phá chúng giải phóng pad. Nhưng D13 không đo pad (pore clogging), nên chưa phân biệt được | [SH] |
| 6 | Giả thuyết Si(OH)4: theo Iler (L19), tốc độ polymer hóa silica hòa tan thấp nhất quanh pH ~2 và tăng dần khi pH lên 3–4. Nếu đúng, item chạy pH 3–4 (WG667B, WG867B, WG86LB, N105Z) sẽ nhạy hơn item pH 2. Chưa có số đo silica hòa tan | [SH – cần đối chiếu trang Iler, như S1 đã ghi]; [EV] |
| 7 | **Cỡ mẫu:** 1 MC, số batch/pad life không ghi trong digest, không có Std hay p-value. Kết luận "Test 2 tốt" chỉ là tín hiệu sàng lọc, chưa đủ để roll-out | [CF] về thiết kế; hiệu quả: [EV] |
| 8 | **Rủi ro chưa được đánh giá trong báo cáo:** nhiễm kim loại từ transducer hoặc tank do cavitation erosion; tăng nhiệt slurry ảnh hưởng plate temperature (plate full contact 22 °C, `01` §2.2); EHS (tiếng ồn) | [SH]; [EV] |

---

## 2. D18 — Tuần hoàn slurry liên tục qua filter (W40 FP, Sep-2024)

### 2.1 Dữ kiện (trích digest) [CF – báo cáo HOYA]
| Hạng mục | Nội dung |
|---|---|
| Vấn đề | OSA và AOI map risky tăng theo slurry life. Ví dụ AOI whole surface, pad 80–100 h: 0.69% (slu 1) → 11.57% (slu 30) |
| Giả thuyết | Pump tắt sau mỗi batch → slurry không được lọc → lắng/kết tụ. Lab: particle size và độ rộng phân bố tăng sau 0/10/20 min không tuần hoàn; pH/visc/cond Δ |
| Thiết kế | 1 MC: Ref (không tuần hoàn liên tục) / Test 1 (filter 1 µm) / Test 2 (filter 0.1 µm); sau đó update 2 MC cho Test 2 |
| Kết quả 1 MC | Test 2: Prate +8.6%, SR +8.7%, AOI O, OSA O. Test 1: Prate +2.2%, SR +1.1%, OSA O. DO/ExDO Δ |
| Kết quả 2 MC (Test 2) | Prate +5.1%, SR +5.8%, AOI O, OSA O, nanowaviness O |
| Pad life | Ref N = 3680 vs Test N = 126 (chỉ có caption) |

### 2.2 Đánh giá
| # | Nhận định | Nhãn |
|---|---|---|
| 1 | Hiệu ứng phụ thuộc cỡ lỗ filter (0.1 µm ≫ 1 µm về Prate). Điều này cho thấy phần gây hại nằm ở vùng hạt **0.1–1 µm**. Colloidal silica sơ cấp nhỏ hơn nhiều so với 0.1 µm, nên đối tượng bị loại là aggregate, glass debris hoặc kết tủa trong vùng kích thước này | [SH] |
| 2 | **Filter 0.1 µm không phân biệt silica aggregate với kết tủa BaSO4 hay glass debris.** Kết quả D18 phù hợp với cả hai cơ chế (a) và (b) ở §0.3. Có một cách phân biệt rẻ và chưa tốn giờ máy: SEM/EDX **filter cake** của Test 2 (Si/O so với Ba/S/Ca/Mg/Al) → R1 | [SH]; phân biệt: [EV] |
| 3 | Hiệu ứng giảm từ +8.6% (1 MC) xuống +5.1% (2 MC). Đây là dấu hiệu điển hình của biến động giữa MC hoặc regression to the mean. Cần ≥ 3 cặp MC, ghép cặp theo thời gian (S1 Part 10) | [CF] về số liệu; nguyên nhân: [EV] |
| 4 | Pad life Ref N = 3680 vs Test N = 126: **mất cân bằng ~29 lần**, khác thời gian và khác MC ⇒ không kết luận được về pad life | [CF] về thiết kế |
| 5 | **Mâu thuẫn cần làm rõ với `02`:** báo cáo W37/4M kết luận ExDO do FPSR chi phối, tức SR tăng thì ExDO tăng. Nhưng D18 có SR +5.8–8.7% mà DO/ExDO vẫn Δ. Khả năng: (i) phép đo ExDO ở D18 có n nhỏ, không đủ phát hiện; (ii) cơ chế SR tăng do "slurry sạch" khác với SR tăng do weight/time; (iii) program đã bù time. → Chuyển Session 01 (§6) | [EV] |
| 6 | D18 cho biết trạng thái hạt là một nguồn biến động theo slurry life. Điều này **bổ sung** chứ không thay thế giả thuyết ion/BaSO4: hai cơ chế có thể cùng tồn tại | [SH] |
| 7 | Liên hệ additive: nếu (a) chiếm ưu thế, additive cần có vai trò dispersant/anti-aggregation (sulfonate, nonionic, S1 Rank 1/5). Nếu (b) chiếm ưu thế, cần vai trò inhibitor/sequestrant (sulfonate, SHMP, S1 Rank 1/4). Polymer sulfonate là ứng viên duy nhất trong shortlist có cơ sở cho **cả hai** vai trò ở pH 2–4 (L1, L17) | [SH] |

---

## 3. D14 — Patent US 8,349,042 B2 (đã xác minh bản gốc)

### 3.1 Trạng thái xác minh [CF – bản gốc Google Patents, đọc ngày 2026-12-17]
- **Nguồn:** https://patents.google.com/patent/US8349042B2/en (host được người dùng cho phép).
- **Bibliographic:**
  - Title: *Polishing liquid and polishing method*.
  - Assignee: Asahi Glass Co Ltd. Inventor: Katsuaki Miyatani.
  - Priority JP 2008-256322 (2008-10-01). Continuation của PCT/JP09/066810. Nộp 2011-03-29; cấp 2013-01-08.
- **Sửa các điểm OCR trong digest:**

| Điểm trong digest (OCR) | Bản gốc | Ghi chú |
|---|---|---|
| Muối NaNO3/Na2SO4 nằm trong claim | **Không.** 8 claim được cấp chỉ bảo hộ hệ **polyether polyamine / polyalkylene polyamine + acid** (HCl, H2SO4, HNO3, HNO2, amidosulfuric), tỷ lệ mol acid/polymer 0.6–1.4, pH ≥ 8 (claim 1). Polymer 0.0001–0.5 mol/L (cl. 2); hạt ≤ 100 nm (cl. 3); pH 9–10 (cl. 4); đối tượng là silicate glass/quartz (cl. 7); glass substrate cho magnetic disk (cl. 8) | Muối NaNO3/Na2SO4 chỉ có trong **mô tả và ví dụ** (aspect (1) trong Summary), không nằm trong claim được cấp |
| Potential bề mặt glass "≤ −90 mV" | **"−90 mV or more"** (cl. 6), tức kém âm hơn −90 mV; ưu tiên ≥ −50 mV | OCR đảo dấu bất đẳng thức |
| pH ≥ 8 | Đúng: pH ≥ 8, ưu tiên 9–10 | — |
| NaNO3 0.1 mol/L → 0.102 µm/min; Na2SO4 → 0.088; không muối → 0.072 | Đúng (Example 1, Example 2, Comparative Example 1; ST-XL 50 nm, 12 mass%) | Xem §3.2 |

### 3.2 Nội dung chính [CF – trích bản gốc]
- **Vấn đề nêu trong patent (Summary):** slurry colloidal silica chỉnh về **phía acid**, khi polish glass chứa oxide kiềm hoặc kiềm thổ (≥ 1 mol%), có thể làm các thành phần này bị **eluted**. Khi đó pH slurry lệch khỏi vùng metastable, colloidal silica coagulate và gel hóa, dẫn đến defect như "polishing không tiến triển".
  - ⇒ Đây là mô tả **trực tiếp** của cơ chế mà W37 nghi ngờ ở HOYA FP (acid pH 2, glass HPG1 có Ba/Ca/Mg). Patent không đưa số liệu thực nghiệm cho nhận định này.
- **Cơ chế đề xuất của patent:** thêm electrolyte → ζ potential của bề mặt glass (ζS) kém âm hơn → giảm lực đẩy điện giữa hạt và glass → hạt tiếp xúc glass nhiều hơn → RR tăng. ζ potential của colloidal silica "scarcely changes", tức dispersion không bị ảnh hưởng (FIG. 1, NaNO3, pH 9).
- **Lý do chọn NaNO3/Na2SO4 (nguyên văn ý):**
  - dễ tăng ζS mà giữ ζ của silica;
  - muối tạo bởi ion kiềm/kiềm thổ eluted với anion của muối "easily soluble in water".
- **Khoảng muối:** 0.01–0.4 mol/L. Trên 0.4 mol/L, ζ của silica giảm và có xu hướng coagulate.
- **Điều kiện ví dụ:**
  - Glass: silicate float glass Na2O 5%, K2O 8%, MgO 11% (mol%); **không chứa Ba**.
  - ζS đo trên **soda lime glass** bằng latex 204 nm (Otsuka ELSZ).
  - Máy Speedfam FAM12B, 12 kPa, 40 rpm, 20 min.
- **Ví dụ (rate µm/min; ζS mV):**

| Ví dụ | Silica (D, %) | Additive | pH | Rate | ζS |
|---|---|---|---|---|---|
| Ex 1 | ST-XL 50 nm, 12% | NaNO3 0.1 mol/L | 9.41 | 0.102 | −48.93 |
| Ex 2 | ST-XL 50 nm, 12% | Na2SO4 0.1 mol/L | 9.27 | 0.088 | −13.56 |
| Comp 1 | ST-XL 50 nm, 12% | — | 9.89 | 0.072 | −165.56 |
| Ex 3 | ST-ZL 80 nm, 12% | NaNO3 0.01 mol/L | 9.30 | 0.054 | −88.09 |
| Ex 4 | ST-ZL 80 nm, 12% | NaNO3 0.1 mol/L (văn bản ghi "NaSO4 content" – lỗi trong bản gốc) | 9.13 | 0.070 | −48.93 |
| Comp 2 | ST-ZL 80 nm, 12% | — | 9.41 | 0.044 | −165.56 |
| Comp 3 | ST-50 30 nm, 14% | NaNO3 0.1 mol/L | 9.30 | 0.029 | −48.93 |
| Comp 4 | ST-50 30 nm, 14% | — | 9.51 | 0.035 | −165.56 |
| Ex 5 | ST-XL 50 nm, 12% | Polyetheramine Mw 600 + HNO3 (mol 1:1) | 9.23 | 0.109 | −24.30 |
| Comp 5 | ST-XL 50 nm, 12% | Polyetheramine:HNO3 = 1.5 | 10.5 | — (viscosity tăng, gel hóa) | — |

- **Nhận xét dữ liệu [CF/SH]:**
  - Mỗi điều kiện chỉ có một giá trị, không có lặp lại hay độ lệch ⇒ không đánh giá được ý nghĩa thống kê.
  - Na2SO4 cho ζS kém âm hơn NaNO3 (−13.56 vs −48.93 mV) nhưng rate thấp hơn (0.088 vs 0.102) ⇒ ζS không giải thích hết rate; còn yếu tố anion đặc thù chưa giải thích [SH].
  - Với hạt 30 nm, NaNO3 làm rate **giảm** (0.035 → 0.029); patent đặt điều kiện hạt ≥ 40 nm.

### 3.3 Khả năng chuyển sang HOYA FP (pH 2, HPG1 có Ba) — chỉ nêu cơ sở có nguồn
| Khía cạnh | Patent | HOYA FP HPG1 (D20) | Đánh giá |
|---|---|---|---|
| pH, điện tích | pH 9–10; glass ζS −165 mV khi không có muối → lực đẩy lớn, muối có đòn bẩy | pH 2; silica gần IEP (S1 §5.A) → lực đẩy hạt–glass vốn nhỏ | Cơ chế "giảm lực đẩy bằng muối" có đòn bẩy nhỏ ở pH 2 **[SH]**. Patent không có dữ liệu ở pH acid ⇒ không chuyển được giá trị RR **[CF]** |
| Nền ion | Nước cất + silica; không có buffer | Đã có citric, Na3PO4, Na2SO4 (0.50% dung dịch 10%), H2SO4, PC2508C-X3 → IS cao | Thêm muối chủ yếu làm tăng IS vốn đã cao **[SH]** |
| Glass | Na/K/Mg silicate, **không có Ba**; ζS đo trên soda lime | HPG1 chứa Ba/Ca/Mg (W37) | Lập luận "muối của ion eluted với anion dễ tan" **không đúng cho Ba²⁺ + SO4²⁻** (BaSO4 Ksp ~10⁻¹⁰ **[CF]**). Với HPG1, chỉ **nitrate** thỏa điều kiện "muối tạo thành dễ tan" của chính patent **[SH]** |
| Cỡ hạt | Hiệu quả ở 50–80 nm; 30 nm thì xấu đi | SIH-18PH: D50 chưa biết (chờ TDS) | Cần TDS trước khi so sánh **[EV]** |
| Hệ polyamine + acid (claim) | pH ≥ 8; amine được proton hóa một phần nhờ acid | Ở pH 2 amine bị proton hóa hoàn toàn → polymer **cationic** → hấp phụ mạnh lên silica/glass mang điện âm yếu → nguy cơ trung hòa điện tích hoặc bridging **[SH – hóa học acid–base của amine]** | **Không đề xuất** đưa hệ polyamine vào FP pH 2 khi chưa có cơ sở riêng. Đồng thời đây là **phạm vi claim của Asahi Glass** (IP) |
| Vấn đề acid-side elution | Patent nêu là động cơ của sáng chế (không có data) | Đúng điều kiện HOYA | Ủng hộ giả thuyết W37 ở mức **[SH (A, patent – không có data)]** |

**Kết luận D14 (cập nhật):**
1. Patent xác nhận ở mức mô tả (không có dữ liệu) rằng slurry silica acid + glass chứa kiềm thổ có nguy cơ coagulation/gel theo elution. Đây là bằng chứng (A, patent) bổ sung cho giả thuyết W37 **[SH]**.
2. Lợi ích RR của NaNO3/Na2SO4 trong patent **không chuyển được** sang pH 2 **[CF – patent chỉ có dữ liệu pH 9–10]**.
3. Lý do khoa học cho SO4 → NO3 ở HPG1 vẫn là **tránh BaSO4**. Chính tiêu chí "muối với ion eluted dễ tan" của patent loại Na2SO4 khi glass có Ba **[SH]**. Hiệu quả thực tế: **[EV]** (R3).
4. Nồng độ 0.01–0.4 mol/L của patent **không dùng** làm điểm thiết kế cho HOYA (khác pH, khác nền ion). R3 giữ nguyên nguyên tắc thay theo đương lượng công thức hiện hành.
---

## 4. Câu hỏi nghiên cứu chờ D15–D17 (.ppt chưa đọc được)
Không suy diễn nội dung từ tên file. Khi có D15 (W3 SO4→NO3), D16 (W42 NaNO3 5MC), D17 (181001 new recipe), cần trả lời:

| # | Câu hỏi | Vì sao quan trọng |
|---|---|---|
| Q1 | Thay **nguồn sulfate nào**: Na2SO4, H2SO4 chỉnh pH, hay cả hai? Acid chỉnh pH mới là gì? | Quyết định SO4²⁻ còn lại → kiểm chứng giả thuyết BaSO4 |
| Q2 | Thay theo **đương lượng nào** (cùng mol Na⁺, cùng ionic strength hay cùng % khối lượng)? | Tách hiệu ứng anion khỏi hiệu ứng IS (logic REF-IS, S1 §8.2) |
| Q3 | Item, glass (HPG1 có Ba hay không), pH, factory/line, MC type, số MC/batch/pad life/slurry life | Kiểm tra tương đương điều kiện (KB Intake SOP bước 5) |
| Q4 | PR/SR **theo slurry life** (slope), không chỉ giá trị trung bình | Mục tiêu chính của S1 là độ dốc PR theo life |
| Q5 | Có đo particle size, ion (Ba, SO4, NO3), SEM/EDX pad/filter không? | Phân biệt cơ chế (a) và (b) |
| Q6 | Kết quả chất lượng: ExDO/DO, AOI, OSA, Ra, defect; có NG nào làm dừng không? | Go/No-Go |
| Q7 | Vì sao D16 (5 MC) không được triển khai, hoặc đã triển khai thành recipe hiện hành? Recipe hiện tại (`01`) vẫn dùng Na2SO4 + H2SO4 | Tránh lặp lại test đã thất bại |
| Q8 | D17 "new slurry recipe" thay đổi những thành phần nào (abrasive, buffer, muối, additive)? | Cập nhật baseline REF |
| Q9 | EHS và nước thải với nitrat đã được đánh giá chưa? | Feasibility |

---

## 5. Research ideas (format Master)

### R1 — Phân biệt cơ chế suy giảm slurry theo life: aggregation hay kết tủa ion · **Data-backed** · Priority **P1**
- **Background:** D13, D18 và refresh @#15 (`02`) đều làm PR tăng và chất lượng tốt hơn khi "làm sạch hoặc làm mới" slurry. Hai giả thuyết cạnh tranh: silica aggregation (D13/D18) và BaSO4/ion (W37).
- **Mechanism:** filter 0.1 µm giữ lại mọi pha rắn 0.1–1 µm. Thành phần của filter cake cho biết pha nào chiếm ưu thế.
- **Hypothesis [SH]:** nếu cơ chế (b) đúng, filter cake cuối life của item HPG1 giàu Ba/S hơn so với GD7S và so với đầu life. Nếu cơ chế (a) đúng, filter cake chủ yếu là Si/O, với PSD aggregate tăng theo life.
- **Experimental design:**
  - Lấy filter 0.1 µm từ MC đang chạy circulation (D18 Test 2) và từ MC Ref, ở slurry #1–5 và #25–30, cho HPG1 và GD7S. Làm SEM/EDX.
  - Song song lấy mẫu slurry #1, 5, 10, 15, 20, 25, 30: ICP (Ba, Ca, Mg, Al, Na, Si), SO4²⁻, silica hòa tan (molybdate), PSD + LPC, pH, conductivity.
  - Không thay đổi program hay slurry, chỉ lấy mẫu.
- **IV:** slurry life; item (HPG1/GD7S); circulation (Ref/0.1 µm). **DV:** tỷ lệ nguyên tố EDX trong filter cake; nồng độ ion; LPC > 0.5 µm; PR/SR batch tương ứng.
- **Expected results:** xác định pha chiếm ưu thế. Đây là gate cho việc chọn vai trò additive (S1 Phase 1) và cho hướng SO4 → NO3.
- **Benefits:** không tốn giờ máy; dùng hệ circulation đang có; trả lời câu hỏi then chốt của cả S1 và D14–D17.
- **Risks:** EDX bán định lượng; Ba có thể đến từ debris glass chứ không phải BaSO4 (cần Ba + S cùng vị trí, hoặc XRD nếu đủ mẫu).

### R2 — Lặp lại ultrasonic có kiểm soát nhiệt độ và % solid · **Data-backed** · Priority **P1**
- **Background:** D13 cho Prate +8.75–10.95% nhưng nhiệt độ và bốc hơi đi cùng mức ultrasonic; mới có 1 MC; đơn vị không nhất quán.
- **Mechanism:** cavitation phá aggregate (dispersion) **hoặc** nhiệt độ/nồng độ tăng làm tăng phần chemical/mechanical của removal.
- **Hypothesis [SH]:** khi giữ nhiệt độ slurry bằng Ref và bù nước theo khối lượng, Prate của mức 6 vẫn cao hơn Ref có ý nghĩa.
- **Experimental design:**
  - Lab trước: slurry M2 (used, #20–30), so sánh ultrasonic mức 6 với Ref **cùng nhiệt độ** (bể ổn nhiệt), đo PSD/LPC/solid % theo thời gian.
  - Thêm một control "gia nhiệt không ultrasonic" đến cùng nhiệt độ với Test.
  - Machine: paired MC/crossover ≥ 3 cặp (S1 Part 10). Mức năng lượng **chỉ dùng mức 6 đã chạy** (D13), không đặt mức mới.
  - Ghi công suất (W), tần số (kHz) và thể tích xử lý từ spec thiết bị.
- **IV:** ultrasonic (off/mức 6); nhiệt độ (bằng Ref / không kiểm soát). **DV:** PSD/LPC, solid %, PR theo slurry life, AOI map risky, SS0, Ra, nhiệt độ plate.
- **Expected:** tách được phần "dispersion thật" khỏi phần nhiệt và nồng độ.
- **Benefits:** nếu dispersion thật có hiệu quả, đây là giải pháp không thêm hóa chất (không ảnh hưởng nước thải).
- **Risks:** nhiễm kim loại do cavitation erosion (cần ICP Fe/Ni/Cr/Ti); mức 9 đã cho AOI X; cần bảo trì transducer.

### R3 — Sulfate-free path (SO4 → NO3) như phép thử giả thuyết BaSO4 · **Hypothesis** · Priority **P2** (gate: R1 cho thấy Ba/S, và có D15–D17)
- **Background:** D14 (pH ≥ 8, chưa xác minh) và D15–D17 (chưa đọc). Ở pH 2–4, lợi ích khả dĩ là loại nguồn SO4²⁻ cho BaSO4 (§3.3).
- **Mechanism:** Ba(NO3)2 tan tốt → không có kết tủa Ba khi nguồn anion là nitrat [CF – độ tan chuẩn]; IS và Na⁺ giữ tương đương.
- **Hypothesis:** slurry không chứa SO4 (cả muối lẫn acid chỉnh pH) có độ dốc PR theo slurry life phẳng hơn so với REF trên glass chứa Ba.
- **Experimental design (lab, chưa lên máy):**
  - Lab turbidity/LPC trong matrix M2 (used slurry) hoặc spike Ba **ở mức ICP đo được** (S1 §8.1; chỉ khi có EHS).
  - So sánh REF (Na2SO4 + H2SO4) với Test (NaNO3 + HNO3). Thay **đương lượng mol Na⁺/anion so với công thức hiện hành** (Na2SO4 10% dùng 0.50%, `01`), có control REF-IS (cùng conductivity).
  - **Không lấy nồng độ 0.1 mol/L từ patent.**
- **IV:** loại anion (SO4/NO3); nguồn acid. **DV:** turbidity, LPC, PSD silica, pH drift, lượng acid refill; sau đó PR theo slurry life.
- **Expected:** nếu turbidity/LPC chỉ tăng ở REF trong matrix có Ba → ủng hộ cơ chế (b).
- **Benefits:** thay đổi công thức rẻ; không thêm polymer.
- **Risks:** NaNO3 là oxidizer; HNO3 ăn mòn; giới hạn nitrat trong nước thải; Hofmeister effect có thể đổi độ bền silica (L8, L9) [EV]; có thể trùng lặp với D15–D17 → chờ đọc trước khi chạy.

### R4 — Silica hòa tan / Si(OH)4 theo slurry life và theo pH item · **Hypothesis** · Priority **P2**
- **Background:** giả thuyết phụ của D13: Si(OH)4 từ glass polymer hóa → hạt lớn.
- **Mechanism [SH – L19, cần đối chiếu trang]:** tốc độ polymer hóa silica hòa tan thấp quanh pH ~2 và tăng ở pH 3–4.
- **Hypothesis:** item pH 3–4 có tốc độ tăng LPC theo slurry life lớn hơn item pH 2, tỷ lệ với silica hòa tan.
- **Design:** gộp vào lấy mẫu R1. Đo silica hòa tan (phương pháp molybdate trên dịch lọc 0.04 µm hoặc ly tâm) + LPC trên 2 item pH 2 và 2 item pH 3–4.
- **IV:** pH item, slurry life. **DV:** silica hòa tan, LPC, PR slope.
- **Expected/Benefit:** nếu đúng, ưu tiên cải tiến (circulation, additive) cho item pH 3–4.
- **Risk:** khác biệt giữa item còn do glass và program → chỉ là so sánh quan sát (observational), không phải nhân quả.

### R5 — Tương tác circulation 0.1 µm × additive · **New idea** · Priority **P3** (sau khi có ứng viên đạt lab S1 §9.5)
- **Background:** circulation 0.1 µm (D18) có thể trở thành điều kiện chuẩn. Polymer additive có thể bị filter giữ lại hoặc làm nghẹt filter (S1 Part 11).
- **Hypothesis [SH]:** hiệu quả của additive và của circulation không cộng gộp. Additive có thể giảm thời gian sống của filter.
- **Design:** factorial 2×2 (circulation off/on × additive 0/dose chọn từ lab), đo filter ΔP/thời gian thay filter, LPC, PR theo life.
- **IV:** circulation, additive. **DV:** filter ΔP, LPC, PR slope, AOI/OSA.
- **Benefit:** tránh chọn additive không tương thích với hệ circulation sẽ được roll-out.
- **Risk:** tốn giờ máy; chỉ làm sau R1–R2.

**Thứ tự đề xuất:** R1 (không tốn giờ máy) → R2 lab → (đọc D15–D17) → R3 lab → R4 song song với R1 → R5.

---

## 6. Cross-topic request → Session 01 (FP Program), qua Master
1. **D18:** SR tăng +5.8–8.7% mà DO/ExDO vẫn Δ. Điều này mâu thuẫn với mô hình "ExDO do FPSR chi phối" trong `02` §4. Đề nghị Session 01 kiểm tra:
   - n và phương pháp đo ExDO trong D18;
   - program có bù time không;
   - cơ chế "slurry sạch" có tăng PR đồng đều theo bán kính (không làm tăng roll-off) hay không.
2. Mọi can thiệp slurry làm PR tăng 5–11% (circulation, ultrasonic, refresh) sẽ đẩy FPSR ra ngoài cửa sổ 0.70–0.85 µm khi program khóa. Đề nghị Session 01 đưa ra **quy tắc bù time hoặc weight** (chỉ dùng các mức đã chạy an toàn) để áp dụng **sau** khi Session 02 xác nhận hiệu ứng. Không chạy đồng thời trên cùng MC.
3. Ultrasonic làm slurry nóng lên (đến 31 °C). Đề nghị Session 01 xác nhận ảnh hưởng của nhiệt độ slurry/plate lên edge profile (`01` §2.4, dressing dùng nhiệt độ nước làm đòn bẩy).
4. D08 cho thấy V1/V2 khác slurry flow (1.6 vs 2.0 L/min) và pad hole (Ø6×24 vs Ø6×40). Đây là biến chung slurry–pad; đề nghị ghi làm covariate khi so sánh dữ liệu giữa factory.

## 7. Cần người dùng / Master
1. Convert D15, D16, D17 sang .pptx.
2. ~~Xác minh D14~~ — **đã xong** (người dùng cho phép host `patents.google.com`, §3).
3. Spec thiết bị ultrasonic của D13: công suất W, tần số kHz, vị trí lắp, thể tích xử lý; giải thích "3/6/9" là mV hay V.
4. D13: số batch/pad life mỗi điều kiện; cột nhiệt độ nào ứng với Ref/Test.
5. D18: trạng thái roll-out hiện tại của circulation 0.1 µm (MC nào đang chạy) → dùng cho R1.

---

## 8. Addendum — So sánh với baseline HPG1 Ref (D20/D21, `docs/kb/HPG1_Ref_Condition.md`, Master)
> D20 (`20250701 HPG1 condition (15,11).xlsx`) là điều kiện HPG1 chuẩn do người dùng chỉ định. Các mục Master còn chờ xác nhận (PC2508C-X3 so với PC2506C; pH 2 so với 2–4; speed P7/P8) **không** được giả định ở đây.

### 8.1 Baseline slurry HPG1 [CF – D20]
- SIH-18PH 19% (4.275 kg/lần); Na2SO4 10% dùng 0.50%; citric 0.65% + Na3PO4 0.65%.
- **Additive PC2508C-X3: 15 mL/tank 9 kg.** Người dùng xác nhận (2026-12-17): hàng HPG1 **hiện đang dùng** PC2508C-X3 **[CF]**.
- Chỉnh về **pH 2** bằng H2SO4 5%; refill H2SO4 5% **5 mL/batch**.
- Life 30 batch (9 L); flow 1.6 ± 0.3 L/min.
- Filter tại máy: inlet 1 µm, outlet 0.1 µm. Filter additive 0.04 µm.
- Ghi "Circulator stop 10 s".

### 8.2 Hệ quả cho các nhận định Round 1
| # | Mục Round 1 | Điều chỉnh khi đối chiếu D20 | Nhãn |
|---|---|---|---|
| 1 | S1 Lab REF (§8.1) và R2/R3/R5 | **REF của HPG1 đã chứa PC2508C-X3.** Mọi lab/machine test cho HPG1 phải dùng REF có PC2508C-X3 ở đúng mức 15 mL/9 kg. Additive mới được đánh giá **trong nền** PC2508C-X3 (khả năng tương tác/tương kỵ là biến mới) | [CF] về công thức; tương tác: [EV] |
| 2 | Shortlist S1 (Rank 3 "PC2506C") | Chưa biết PC2508C-X3 và PC2506C có phải hai chất khác nhau không → **giữ tách riêng**. Cần TDS/SDS cho **cả hai** | [EV] |
| 3 | D20 bảng Test 2 "giống GD7S + PC2508C-X3" (4 MC, pad > 40 h) | Cho thấy PC2508C-X3 là thành phần **khác** giữa slurry HPG1 và GD7S. Kết quả của test này (nếu có) là dữ liệu nội bộ trực tiếp nhất về additive cho HPG1 → cần lấy | [CF] về thiết kế; kết quả: chưa có |
| 4 | R3 (SO4 → NO3) | Với HPG1, nguồn SO4²⁻ gồm Na2SO4 0.50% của dung dịch 10% **và** H2SO4 5% (chỉnh về pH 2 + refill 5 mL/batch × 30 batch). Refill liên tục đồng nghĩa với cung cấp SO4²⁻ liên tục theo slurry life. Điều này củng cố nhận định "đổi riêng Na2SO4 không loại hết sulfate" | [CF] về công thức; ảnh hưởng BaSO4: [SH] |
| 5 | R4 (Si(OH)4 theo pH) | HPG1 chạy **pH 2**, vùng mà theo Iler (L19) polymer hóa silica hòa tan chậm nhất ⇒ với HPG1, giả thuyết Si(OH)4 của D13 có cơ sở **yếu hơn**. R4 giữ cho các item pH 3–4 (nếu pH 2–4 được xác nhận cho item khác) | [SH – cần đối chiếu trang Iler] |
| 6 | D18 (circulation) | Ref hiện tại đã có outlet filter 0.1 µm và ghi "Circulator stop 10 s". **Chưa rõ** concept tuần hoàn liên tục của D18 (Sep-2024) đã được áp dụng vào Ref (Jul-2025) hay chưa. Nếu đã áp dụng, hiệu ứng +5–9% của D18 đã nằm trong baseline, và R1 phải so sánh với trạng thái trước đó qua dữ liệu lịch sử | [EV] – cần xác nhận |
| 7 | D13 (ultrasonic, nhiệt độ) | Baseline nhiệt độ HPG1: RO mixing 23.5 ± 0.5 °C; plate trước slurry #1 23.5 ± 0.5 °C; full contact 22 °C; inlet joban & slurry tank 17.0 °C (ghi "VB"). Mức D13 Test 3 (31 °C) cao hơn rõ so với các mức này ⇒ confounding nhiệt độ ở §1.2 càng quan trọng. R2 phải giữ nhiệt độ slurry theo spec D20 | [CF] về spec; ảnh hưởng: [EV] |
| 8 | Filter additive 0.04 µm | Mọi additive polymer mới (sulfonate, nonionic) cho HPG1 nếu đi theo đường additive sẽ qua 0.04 µm ⇒ thêm **filterability qua 0.04 µm** vào lab acceptance (bổ sung S1 §9.5) | [CF] về hệ lọc; filterability: [EV] |

### 8.3 Câu hỏi bổ sung (gửi Master/người dùng)
1. PC2508C-X3 (đang dùng cho HPG1 – đã xác nhận): TDS/SDS, chức năng; có phải cùng họ với PC2506C không. Kết quả test "GD7S + PC2508C-X3" trong D20/D21.
2. "Circulator stop 10 s" có phải là kết quả áp dụng D18 không? Những MC nào đang chạy tuần hoàn liên tục?
3. Slurry tank 17.0 °C (ghi "VB") có áp dụng cho V1 HPG1 không?

### 8.4 Cập nhật từ Master (người dùng xác nhận)
- Ref HPG1 speed: pad life < 40 h → 15/11; pad life > 40 h → 15/8 **[CF – người dùng xác nhận qua Master]**.
- Hệ quả: khi phân tích hoặc thiết kế test slurry treatment (D13, D18, R1, R2, R5), **phân tầng theo pad life < 40 h / > 40 h**, vì speed đổi theo pad life và là covariate của PR, AOI và OSA. Trong machine test, ghép cặp Test/Ref trong cùng tầng pad life.

---

## 9. Addendum — Trả lời cross-topic từ Session 01 (X1–X4, qua Master)
> Không tạo số liệu mới. Mọi số liệu trích từ D08–D13, D18, D20, `01`, `02`. Mức bằng chứng: **Data-backed** = có test HOYA (ghi cỡ mẫu); **Association** = chỉ là tương quan quan sát trong bảng factor; **Hypothesis** = cơ chế đề xuất, chưa có dữ liệu.

### 9.1 X1 — D18 circulation: phân vai
- **Session 02 (cơ chế slurry):**
  - pha nào bị filter 0.1 µm giữ lại (R1);
  - PSD/LPC theo thời gian dừng tuần hoàn;
  - silica aggregate hay kết tủa/debris;
  - tương tác với PC2508C-X3 và filter 0.04 µm.
- **Session 01 (hệ quả edge/FPSR):**
  - vì sao SR +5.8–8.7% mà DO/ExDO Δ;
  - quy tắc bù time/weight để giữ FPSR trong 0.70–0.85 µm.
- **Giao diện:** Session 02 cung cấp *PR(slurry life)* của slurry đã xử lý; Session 01 dùng nó làm đầu vào để tính FPSR. Không chạy test của hai session trên cùng MC cùng lúc.

### 9.2 X2 — Định lượng slurry aging làm covariate chung
**Nguyên tắc:**
- Dùng các đại lượng **độc lập với response** (PR, SR, ExDO) để tránh vòng lặp. PR chỉ dùng làm chỉ số *chức năng* trong phân tích riêng, không dùng làm covariate cho chính PR.
- Không gộp thành một chỉ số tổng hợp cho đến khi có dữ liệu chứng minh các đại lượng tương quan với nhau.

| Tier | Đại lượng | Nguồn sẵn có | Ghi chú |
|---|---|---|---|
| 0 – đã ghi trong vận hành | **Slurry # (1–30)** | Mọi data sheet; D20 P-time theo slurry life | Proxy cơ bản. Không có đơn vị vật lý |
| 0 | **Tổng thời gian polish tích lũy trên slurry** = Σ P-time từ slurry #1 | P-time theo slurry life (D20: 6.5 → 8 min) + log batch | Phản ánh lượng glass đã bị lấy đi tốt hơn slurry # khi P-time thay đổi theo life |
| 0 | **Tổng removal tích lũy** = Σ (SR × số disk × diện tích) | SR từng batch (QC flow) | Proxy trực tiếp nhất cho lượng ion và debris glass đưa vào slurry [SH]. Cần số disk/batch và OD/ID |
| 0 | **Thể tích H2SO4 refill tích lũy** | D20: 5 mL/batch (cố định); `01`: 3–13 mL/batch tùy item | Nếu refill cố định thì chỉ là hàm của slurry #. Có thông tin chỉ khi refill theo pH thực tế |
| 0 | pH trước refill | Kiểm tra mỗi 4 h (`01`) | Tốc độ tiêu thụ H⁺ ~ tốc độ leach/phản ứng [SH] |
| 0 | Thời gian từ khi pha (h), số lần/tổng thời gian dừng tuần hoàn | Log tank; D18 (dừng tuần hoàn làm PSD tăng) | Slurry hủy sau 2 ngày (`01`) |
| 1 – đo rẻ, cần thêm | Conductivity, turbidity, LPC > 0.5 µm, solid % | Chưa có dữ liệu hệ thống; D13/D18 có PSD rời rạc | Đề xuất đo ở slurry #1, 5, 10, 15, 20, 25, 30 (S1 Part 10) |
| 2 – lab | ICP (Ba, Ca, Mg, Al, Na, Si), SO4²⁻, silica hòa tan, SEM/EDX filter/pad | W37 đang làm (`02` §3.8); R1, R4 | Dùng để chọn proxy Tier 0/1 tốt nhất |

**Đề xuất:**
- (1) Trước mắt dùng **slurry #** cộng **removal tích lũy** (nếu tính được) làm covariate, phân tầng theo pad life < 40 h / > 40 h.
- (2) Sau R1, hồi quy Tier 2 theo Tier 0 để chọn proxy vận hành rẻ nhất có tương quan cao nhất với ion và LPC.
- (3) Mô hình chung cho cả hai session: `Y ~ Treatment + aging_proxy + pad_life_stratum + Treatment×aging_proxy + (1|MC)`.

### 9.3 X3 — Taxonomy defect ↔ giả thuyết nguồn
| Defect / chỉ số | Mô tả (theo báo cáo) | Nguồn: program | Nguồn: slurry | Ghi chú |
|---|---|---|---|---|
| **OSA – scratch / rubbing** | Scratch và rubbing trên bề mặt | **Data-backed:** D11/D12 giảm tốc đột ngột ở bước cuối 15→4 rpm; đổi sang 8/10 → OSA giảm ~55–80% (Line 1/2/4, AOI 117k–371k pcs) | **Data-backed, n nhỏ:** D18 circulation → OSA O (1–2 MC) | Hai nguồn đều có bằng chứng → phân loại OSA theo **hình thái** (rubbing/dính joban → program; scratch ngẫu nhiên tăng theo slurry life → slurry) [Hypothesis] |
| Disk dính joban trên | 6% → 24% khi pad > 40 h | **Data-backed:** D11 (24% → 14% khi đổi speed bước cuối) | Hypothesis: màng slurry mỏng, sức căng bề mặt (D11) – liên quan đến tính chất slurry nhưng chưa test | — |
| **AOI map risky – whole / half surface** | Micro pit sâu ~6.3 nm, rộng ~0.57 µm; tiny scratch (D13) | Không có test program nào báo cáo ảnh hưởng | **Data-backed, n nhỏ:** D13 ultrasonic mức 6 O, mức 9 X (1 MC); D18 circulation 0.1 µm O (1–2 MC). **Association:** tăng theo slurry life × pad life (D18: 0.69% → 11.57% ở pad 80–100 h) | Nguồn chính được xem là slurry [Hypothesis có dữ liệu ủng hộ]; tương tác với pad life chưa tách được |
| **OD rough / HMS OD / SectorMax OD** | Rough vùng OD, chủ yếu Top side (D08) | **Data-backed:** D08 speed 15/8, 10/6 (2 MC) cải thiện; D09 áp dụng 15/8 cho pad > 40 h: NG ~5.4% → 0%; D10 2-step tăng SectorMax OD +11% | **Association:** D08 bảng factor "slurry life tăng từ slurry 10 khi pad > 60 h"; không có test slurry | Nguồn chính là program/pad [Data-backed]; slurry chỉ là tương quan |
| Nanowaviness / NW, MW | — | — | **Data-backed, n nhỏ:** D18 O (2 MC); refresh @#15 NW/MW −2.9% (`02` §3.8, 1 MC) | Slurry [Hypothesis có dữ liệu ủng hộ] |
| SS0 | — | — | D13 O (mức 6, 1 MC) | Định nghĩa SS0 cần xác nhận |
| Z-channel / scratch HLAO (deck v20) | — | Chưa phân tích trong Round 1 | Chưa phân tích | Cần Session 01 cung cấp định nghĩa |

**Đề xuất chung:**
- Mỗi data sheet defect ghi kèm slurry #, pad life (< 40 / > 40 h), MC, program version.
- Defect nào có cả hai nguồn khả dĩ (OSA) cần phân loại theo hình thái (ảnh AOI/OSA) trước khi gán nguyên nhân.

### 9.4 X4 — Chuyển kết quả additive giữa HPG1 và GD7S
| Khác biệt | HPG1 | GD7S | Nguồn | Hệ quả cho additive |
|---|---|---|---|---|
| Glass | Chứa Ba, Ca, Mg (W37) | Thành phần chưa có trong repo | `02` §3.9 | Giả thuyết BaSO4/ion chỉ áp dụng cho HPG1 cho tới khi có thành phần GD7S. Additive vai trò inhibitor/sequestrant **không chuyển** sang GD7S nếu không có cơ sở |
| Slurry | Ref có **PC2508C-X3** 15 mL/9 kg; pH 2 | D20 Test 2 ghi "GD7S + PC2508C-X3" ⇒ slurry GD7S có vẻ không có PC2508C-X3 (cần xác nhận); pH GD7S chưa ghi trong D20 | D20; `01` | REF khác nhau → kết quả additive phải test riêng trên từng REF |
| P-time | Trung bình 7.02 min (D20); ~7.02 (D12) | ~6.5 min (D12) | D12, D20 | Aging proxy theo removal tích lũy khác nhau ở cùng slurry # |
| SR / ExDO | SR +4.2%, ExDO +31.4% so với GD7S (cùng target 0.8 µm) | — | `02` §3.1 | Độ nhạy ExDO với PR khác nhau → cùng ΔPR do additive cho hệ quả edge khác nhau (thuộc Session 01) |
| Speed theo pad life | < 40 h 15/11; > 40 h 15/8 (người dùng xác nhận) | H10: 15/11, 15/8 khi pad > 40 h (`01`) | Master; `01` | Tương tự, nhưng vẫn phân tầng |
| OSA | D12: GD7S tham chiếu HPG1 vì HPG1 có OSA tốt hơn | — | D12 | Baseline defect khác nhau → effect size không so sánh trực tiếp |

**Quy tắc chuyển giao [đề xuất]:**
- (1) Kết quả lab hóa keo (PSD, LPC, filterability trong slurry tươi M1) có thể dùng chung **chỉ khi** REF giống nhau (abrasive, buffer, pH, additive nền).
- (2) Kết quả trên used slurry (M2) và trên máy **không chuyển** giữa item; phải test lại ít nhất ở mức lab M2 với slurry đã dùng của item đích.
- (3) Ghi rõ item trong mọi kết luận.
