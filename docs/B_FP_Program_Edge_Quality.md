# TOPIC B — OPTIMIZE FP PROGRAM → EDGE QUALITY (Technical Review)

> Phần của bộ tài liệu R&D FP. Ký hiệu bằng chứng: **[K]** kiến thức xác lập · **[L]** tài liệu/patent [R#] · **[H]** giả thuyết kỹ thuật · **[E]** cần xác nhận bằng thí nghiệm. Danh mục [R#] ở [00_Executive_Summary_and_Actions.md](00_Executive_Summary_and_Actions.md).

## B0. Định nghĩa cần chốt trước khi phân tích

Các chỉ tiêu và thông số dưới đây là **thuật ngữ nội bộ/đặc thù máy**. Tài liệu này **không tự giả định định nghĩa**; HOYA cần cung cấp:

| Thuật ngữ | Cần xác nhận |
|---|---|
| **DO** | Dub-off (roll-off) được đo thế nào: điểm tham chiếu (radius), vùng đo, đơn vị, OD và/hoặc ID edge, mặt trên/mặt dưới. *Cập nhật (02 §2.3): báo cáo 4M có 'OD edges – Dub off', chưa có định nghĩa/số liệu* |
| **ExDO** | **Đã xác nhận một phần (02 §2.2) [D]:** Ex (Extra) **OD** Dub-off, đơn vị nm, đo bằng **Microxam** tại FVI/Final-CL, side A/B; spec UL 40 / ARUL 38 / ARLL −10 / LL −15. ExDO (+) cao = roll-off, thấp/âm = ski-jump. **Còn thiếu:** bán kính tham chiếu, thuật toán fit |
| **Edge profile** | Thiết bị (optical profiler, interferometer, stylus), vị trí đo (số điểm theo góc), filter, chỉ số đặc trưng (ski-jump, roll-off height/length, slope) |
| **FPSR** | **Đã xác nhận (02 §2.1) [D]: FPSR = FP Stock Removal (µm)**, target 0.80 µm, cửa sổ thực nghiệm 0.70–0.85 µm (báo cáo W37). **Không phải tỷ số tốc độ.** Còn thiếu: phương pháp đo SR (điểm đo, máy đo, trung bình disk/batch) |
| **Pressure/Weight** | Load tổng hay áp suất danh nghĩa (kPa); có profile ramp-up/ramp-down theo step? |
| **Polishing time** | Tổng hay theo từng step trong program |

> Glass disk có **lỗ trung tâm** → tồn tại **hai cạnh: OD edge và ID edge**, chịu điều kiện tiếp xúc và vận tốc khác nhau. Mọi phân tích edge phải tách OD/ID và mặt trên/dưới (upper/lower surface) vì DSP có hai platen với tốc độ khác nhau.

---

## B1. Cơ chế polishing trong Double-Sided Polishing

### B1.1 Preston equation
- **[L/K]** Preston (1927) [R9]: MRR = Kp · P · V, với P là áp suất tiếp xúc cục bộ, V là vận tốc tương đối cục bộ, Kp là hệ số tổng hợp (slurry chemistry, pad, abrasive, nhiệt độ).
- **Removal cục bộ** tại vị trí x trên disk sau thời gian T: **h(x) = ∫₀ᵀ Kp(x,t) · p(x,t) · |v_rel(x,t)| dt**. Edge profile được hình thành bởi **sự không đồng đều của p(x,t) và v(x,t) tại vùng cạnh** so với vùng giữa.
- **Giới hạn [K/L]:** Kp không phải hằng số — phụ thuộc nhiệt độ (tăng theo friction heat), lubrication regime (giảm khi hydrodynamic film hình thành ở V cao/P thấp), pad glazing, slurry life. Nhiều nghiên cứu ghi nhận quan hệ phi tuyến (MRR ∝ P^a·V^b với a, b ≠ 1, hoặc có ngưỡng) [R11 review Luo & Dornfeld].

### B1.2 Contact mechanics & pad deformation & edge pressure concentration
- **[K]** Pad là vật liệu viscoelastic và (thường) xốp/compressible. Disk "lún" vào pad; tại cạnh disk, pad bị nén bên dưới disk nhưng không bị nén ngay bên ngoài cạnh → **gradient biến dạng → tập trung ứng suất tại cạnh** (tương tự bài toán punch cứng trên nền đàn hồi: ứng suất có xu hướng tăng mạnh gần mép).
- **[L]** Mô phỏng FEM cho DSP silicon wafer [R12] (Materials 2024): edge roll-off liên quan tới trạng thái tiếp xúc và tập trung ứng suất tại cạnh do pad bị nén mạnh tại đó; có ngưỡng thông số làm thay đổi phân bố ứng suất cạnh. *(Wafer silicon — chỉ tham khảo cơ chế.)*
- **[L]** Patent về glass substrate cho magnetic disk [R13] mô tả: glass plate lún sâu vào pad làm **kéo dài vùng tiếp xúc pad tại cạnh** → tăng dub-off; và áp suất cao cục bộ tại cạnh do biến dạng pad. Một patent khác trong nhóm đề xuất khoảng áp suất kèm lập luận rằng áp suất không quá thấp giúp giảm roll-off — cho thấy **quan hệ pressure–roll-off không đơn điệu** và phụ thuộc thiết kế pad/hệ thống.
- **Chuỗi nhân quả tổng quát:**

```
Pressure / Weight
   → độ lún (sinking) của disk vào pad (phụ thuộc pad compressibility, thickness, hardness, nhiệt độ, pad life)
      → phân bố áp suất tiếp xúc p(r) gần cạnh (đỉnh áp suất + vùng chuyển tiếp)
         → removal cục bộ h(r) = ∫Kp·p·v dt (khi v gần đều)
            → roll-off/dub-off tại OD & ID; ski-jump nếu áp suất sát mép giảm
               → Edge profile, DO, ExDO
```

### B1.3 Relative velocity distribution & carrier/machine kinematics (DSP planetary)

**[K] Kinematics phẳng chuẩn** (các ký hiệu là ký hiệu phân tích; dấu chiều quay phải được xác nhận theo máy):

- Platen (upper hoặc lower) quay với ω_p.
- Tâm carrier quay quanh tâm máy (revolution) với ω_c ở bán kính R_c.
- Carrier tự quay (absolute rotation) với ω_s.
- Một điểm trên disk cách tâm carrier vector ρ (giả sử disk cố định trong lỗ carrier; disk thực tế có thể tự xoay trong lỗ — xem dưới).

Vận tốc tương đối của điểm đó so với platen:

**v_rel = (ω_c − ω_p)·ẑ × R_c + (ω_s − ω_p)·ẑ × ρ**

Hệ quả [K]:
1. Nếu **ω_s = ω_p**, |v_rel| = |ω_c − ω_p|·R_c → **vận tốc đồng đều trên toàn bề mặt** carrier (theo trung bình thời gian).
2. Khi ω_s ≠ ω_p, thành phần thứ hai tạo **chênh lệch vận tốc theo vị trí** → removal không đều theo bán kính → ảnh hưởng hình dạng (bao gồm vùng cạnh).
3. Trong DSP, upper và lower platen thường có ω khác nhau (và có thể ngược chiều) → **không thể đồng thời thỏa ω_s = ω_p cho cả hai mặt** → **profile mặt trên và mặt dưới có thể khác nhau**.

Liên hệ với gear (planetary, bán kính pitch r_sun, r_int; tốc độ ω_sun, ω_int) [K]:
- **ω_c = (ω_sun·r_sun + ω_int·r_int) / (r_sun + r_int)**
- **ω_s = (ω_int·r_int − ω_sun·r_sun) / (r_int − r_sun)**

*(Dấu và quy ước chiều phải hiệu chỉnh theo máy thực tế.)*

- **[L]** Phân tích kinematics và speed ratio trong DSP: Zhang et al. (2022) [R14] xây dựng phương trình kinematics và cho thấy MRR/uniformity phụ thuộc tỷ số tốc độ gear; Satake et al. (2025) [R15] phân tích **sự tự xoay của workpiece trong lỗ carrier** — yếu tố then chốt cho removal đồng đều. Kết quả trên SiC/wafer — chỉ tham khảo phương pháp.

### B1.4 Material removal distribution & Edge formation
- **[K]** Tại cạnh disk: (a) đỉnh/biến đổi áp suất (B1.2), (b) điều kiện slurry khác (slurry vào/ra tại mép, film dày hơn hay mỏng hơn), (c) nhiệt độ cục bộ, (d) với ID edge: bán kính nhỏ, độ cong lớn, tiếp xúc pad khác OD.
- **[K]** **Overhang/trajectory:** nếu quỹ đạo disk đi ra ngoài mép trong/ngoài platen (overhang), pad tại mép platen có biến dạng khác → thay đổi áp suất cục bộ khi disk đi qua.

### B1.5 Giới hạn của mô hình lý thuyết trong sản xuất
| Giới hạn | Hệ quả |
|---|---|
| Kp thay đổi theo nhiệt độ, slurry life, pad life | Preston dự đoán sai theo thời gian; cần mô hình thực nghiệm |
| Pad viscoelastic, glazing, wear không đều theo bán kính platen | Áp suất thực khác mô phỏng; profile thay đổi theo pad life |
| Disk tự xoay trong lỗ carrier không kiểm soát | Kinematics thực khác lý thuyết |
| Platen không phẳng, biến dạng nhiệt, dressing history | Removal không đều cấp máy (machine-specific) |
| Incoming shape (sau công đoạn trước) | Edge profile sau FP = incoming + thay đổi do FP; **phải đo incoming** |
| Đo edge có sai số đáng kể so với hiệu ứng cần phát hiện | Cần MSA trước |

---

## B2. Ảnh hưởng của từng thông số FP

> Chiều hướng ảnh hưởng dưới đây là **giả thuyết cơ chế [H]**. Không mặc định tăng hay giảm thông số luôn cải thiện chất lượng.

### A. Pressure / Weight
| Khía cạnh | Phân tích |
|---|---|
| 1. Cơ chế | Tăng áp suất → tăng lực tiếp xúc hạt–glass (Preston) + tăng độ lún vào pad → thay đổi phân bố áp suất cạnh [K][L] |
| 2. Stock removal | Tăng (thường gần tuyến tính trong vùng vận hành; có thể bão hòa/phi tuyến) [K][L] |
| 3–5. ExDO/DO/edge | **Không đơn điệu [L][R13]**: áp suất cao → lún sâu → vùng tiếp xúc cạnh dài và tập trung ứng suất → DO có thể tăng; áp suất quá thấp → tiếp xúc không ổn định/hydroplaning → cũng có thể xấu. Cần xác định thực nghiệm [E] |
| 6. Variation | Áp suất cao → friction, nhiệt độ cao, carrier vibration → có thể tăng variation [H] |
| 7. Pad life | Pad mới cứng/compressibility khác pad cũ; cùng pressure cho độ lún khác → tương tác pressure × pad life [H] |
| 8. Machine condition | Độ phẳng platen, phân bố tải giữa các vị trí (load cell, air bag) khác máy → cùng setpoint ≠ cùng áp suất thực [H] |
| 9. Capacity | Pressure cao → RR cao → time ngắn hơn → capacity tăng; giảm pressure để cải thiện edge thường trả giá capacity [K] |

### B. Polishing time
| Khía cạnh | Phân tích |
|---|---|
| 1. Cơ chế | Thời gian tích lũy removal; DO thường tăng theo lượng removal [K/H] |
| 2. Stock removal | ≈ RR × time (RR có thể thay đổi trong cycle do nhiệt độ) |
| 3–5. Edge | Nếu DO tỷ lệ với removal, giảm time giảm DO nhưng có thể không đủ removal để loại bỏ defect/roughness từ công đoạn trước. Cần biết **removal tối thiểu cần thiết** [E] |
| 6. Variation | Time dài → tích lũy sai lệch giữa vị trí; time ngắn → nhạy với giai đoạn ramp-up [H] |
| 7. Pad life | RR giảm theo pad life → cùng time cho removal khác → nếu program bù time theo pad life, edge thay đổi [H] |
| 9. Capacity | Trực tiếp |

> **Quan trọng:** Pressure, speed và time đều thay đổi **lượng removal**. Để tách hiệu ứng "**hình dạng**" khỏi hiệu ứng "**lượng**", nên phân tích **DO chuẩn hóa theo removal** (ví dụ DO / stock removal) hoặc thiết kế giữ **stock removal mục tiêu không đổi** (điều chỉnh time theo RR dự kiến), hoặc đưa stock removal vào mô hình như covariate.

### C. Rotational speed (platen/sun/internal gear)
| Khía cạnh | Phân tích |
|---|---|
| 1. Cơ chế | Thay đổi |v_rel| và **phân bố** v_rel (B1.3); thay đổi lubrication regime (Stribeck: tham số ~ η·V/P) → V cao, P thấp → film slurry dày, giảm tiếp xúc [K] |
| 2. Stock removal | Tăng theo V trong vùng tiếp xúc trực tiếp; có thể bão hòa/giảm khi vào vùng hydrodynamic [K/L] |
| 3–5. Edge | Thay đổi **tỷ lệ tốc độ** giữa các trục thay đổi phân bố vận tốc → có thể làm cạnh nhận removal nhiều/ít hơn so với tâm [H]; film slurry tại mép có thể khác [H] |
| 6. Variation | Speed cao → vibration, nhiệt; có thể thay đổi sự tự xoay của disk trong carrier [H][L R15] |
| 7–8. Pad/machine | Tương tác với pad groove, độ phẳng platen [H] |
| 9. Capacity | Speed cao → RR cao → time ngắn |

### D. FPSR (= FP Stock Removal) và tỷ số tốc độ
**Cập nhật theo báo cáo nội bộ (xem `02_RS-F_ExDO_FPSR_Report_Review.md`):** FPSR là **lượng stock removal tại FP (µm)**, là *kết quả* của pressure × time × PR (slurry life, pad life). Dữ liệu W37/4M cho thấy ExDO tăng theo FPSR. Cửa sổ thực nghiệm 0.70–0.85 µm cho ExDO 15–25 nm [D]. Khi giảm weight nhưng bù time để giữ SR, ExDO **không đổi** [D, 1 MC] ⇒ pressure tác động ExDO chủ yếu **thông qua** FPSR [H, cần lặp lại].

Phần phân tích kinematics bên dưới (B3, chỉ số κ) **giữ nguyên nhưng đổi vai trò:** đó là phân tích **tỷ số tốc độ upper/lower** (một factor riêng), **không phải FPSR**. Tỷ số tốc độ chủ yếu thay đổi **phân bố** v_rel hơn là giá trị trung bình [H]. Lưu ý: W37 ghi nhận thay đổi speed gây **OD Rough defect** [D].

### Nonlinear effects, interactions, trade-off
| Loại | Ví dụ khả dĩ [H] |
|---|---|
| Nonlinear | DO vs pressure có cực trị; RR vs speed bão hòa; edge vs pad life có giai đoạn break-in |
| Interaction | Pressure × speed (qua Stribeck η·V/P); Pressure × pad life (qua độ cứng pad); FPSR × time; FPSR × pad life (pad mòn không đều theo bán kính platen) |
| Trade-off | Giảm pressure/time cải thiện DO nhưng giảm capacity hoặc removal chưa đủ; tối ưu speed ratio cải thiện uniformity nhưng có thể giảm RR |

---

## B3. Nghiên cứu chuyên sâu FPSR

> **Cập nhật:** FPSR = FP Stock Removal (µm). Mục B3.0 dưới đây là kế hoạch đúng cho FPSR. Các mục B3.1–B3.2 gốc (viết khi chưa có định nghĩa) **áp dụng cho tỷ số tốc độ upper/lower/carrier**, đọc "FPSR" ở đó là "speed ratio".

### B3.0 FPSR (stock removal) ↔ ExDO — kế hoạch dựa trên dữ liệu nội bộ
1. **Định lượng quan hệ ExDO–FPSR** từ dữ liệu per-batch (`Sum HPG1.xlsm`, `Tendency ExDO.xlsx`): mixed model `ExDO ~ SR + slurry_life + pad_life + weight + (1|MC)`, mediation (slurry life → SR → ExDO), segmented regression quanh slurry #20 [E].
2. **Kiểm chứng cửa sổ 0.70–0.85 µm:** báo cáo chưa nêu n và khoảng tin cậy. Cần tính tolerance interval của ExDO theo từng bin SR [E].
3. **Tách "lượng" và "áp lực":** lặp test 600 kg + time bù (SR = Ref) trên ≥ 3 MC, đánh giá bằng TOST [E]. Nếu tương đương, FPSR là biến điều khiển duy nhất cần tối ưu.
4. **Giữ FPSR trong cửa sổ theo slurry life:** weight thấp ở slurry đầu (đã roll-out), bù ở slurry cuối hoặc slurry refresh @#15 (đã test 1 MC) [E].
5. **Ràng buộc chất lượng của từng "công cụ" đạt FPSR:** time ngắn → HMS Wq xấu; speed → OD rough; weight 600 kg → Ra/Rq tăng nhẹ (cần đánh giá theo spec) [D].

### B3.1 Dữ liệu cần thiết để xây dựng mô hình FPSR
| # | Dữ liệu | Mục đích |
|---|---|---|
| 1 | Định nghĩa FPSR từ manual máy/maker (công thức, tên đầy đủ) | Tránh giả định |
| 2 | Model máy, maker, cấu hình (4-way/2-way drive) | Xác định các trục quay độc lập |
| 3 | Tốc độ & chiều quay: upper platen, lower platen, sun gear, internal gear (theo từng step program) | Tính ω_c, ω_s, v_rel |
| 4 | Kích thước: pitch radius sun/internal gear, bán kính platen (trong/ngoài), số răng carrier, vị trí & đường kính lỗ carrier, khoảng cách tâm lỗ–tâm carrier | Mô phỏng quỹ đạo |
| 5 | Kích thước disk (OD, ID), độ dày, số disk/carrier, số carrier | Overhang, mật độ tải |
| 6 | Pad: loại, độ dày, hardness, compressibility, groove pattern | Contact model |
| 7 | Dữ liệu lịch sử FPSR vs edge (nếu FPSR từng được thay đổi) | Kiểm chứng mô hình |
| 8 | Có quan sát/đo sự tự xoay của disk trong lỗ carrier không | Kinematics thực |

### B3.2 Phân tích (sau khi có dữ liệu)
1. **FPSR ↔ relative velocity:** biểu diễn FPSR theo (ω_upper, ω_lower, ω_sun, ω_int) → tính ω_c, ω_s → v_rel(ρ) cho mặt trên và mặt dưới (B1.3).
2. **FPSR ↔ radial removal profile:** mô phỏng quỹ đạo (trajectory density) + tích phân |v_rel| theo thời gian tại mỗi bán kính disk → **profile removal dự đoán theo kinematics** (giả định p đều). So sánh với profile đo thực tế để tách phần do kinematics và phần do contact mechanics.
3. **FPSR ↔ edge profile:** so sánh tỷ số removal (edge / center) dự đoán theo các mức FPSR.
4. **FPSR × pressure distribution:** kinematics quyết định *v*, pressure quyết định *p* — tác động nhân (Preston) → có thể có tương tác trên DO [H].
5. **FPSR × polishing time:** time cần đủ để hoàn thành nhiều chu kỳ quỹ đạo (trajectory averaging); time ngắn + một số tỷ số tốc độ đặc biệt (gần tỷ số nguyên) → quỹ đạo lặp, không đều [K].
6. **FPSR × pad condition:** quỹ đạo quyết định vùng pad bị dùng nhiều → mòn pad không đều theo bán kính platen → thay đổi profile theo pad life [H].
7. **Khả năng cải thiện ExDO/DO:** [H] — có tiềm năng nếu edge removal bị chi phối một phần bởi phân bố vận tốc; không cải thiện nếu chi phối chủ yếu bởi contact mechanics (pad sinking). Mô hình kinematics (bước 2) cho phép đánh giá sơ bộ **trước khi tốn máy test**.
8. **Rủi ro khi thay đổi FPSR:** chênh lệch mặt trên/dưới; carrier stress/vibration, rủi ro vỡ carrier/disk; thay đổi RR → thay đổi time; mòn pad không đều; vượt giới hạn cơ khí của máy (phải xác nhận với maker/maintenance).

---

## B4. Phân tích Historical Production Data

### B4.1 Data cleaning
1. Hợp nhất dữ liệu theo khóa **batch/lot – machine – timestamp**; kiểm tra trùng lặp, đơn vị, timezone.
2. Loại/đánh dấu: batch có alarm, rework, test lot, thay pad/dressing giữa batch, dữ liệu thiếu chỉ tiêu chính.
3. Outlier: xác định bằng lý do vật lý (ghi chú sản xuất) trước, thống kê (IQR, robust z) sau; **không xóa outlier chỉ vì thống kê** — đánh dấu và phân tích độ nhạy.
4. Xác nhận MSA của ExDO/DO: thay đổi thiết bị đo, recipe đo, hiệu chuẩn theo thời gian → biến cờ "measurement period".
5. Tạo biến dẫn xuất: RR = stock removal/time; DO/removal; pad life (giờ/batch); slurry life; thời gian từ lần dressing gần nhất.

### B4.2 Data stratification
Phân tầng theo: Product → Machine type → Machine ID → Program/recipe version → Pad-life bins (ví dụ theo quartile hoặc giai đoạn break-in/stable/end) → Slurry lot → Thời kỳ (tháng/quý, thay đổi 4M).

### B4.3 Correlation analysis
- Spearman (robust với phi tuyến đơn điệu) + Pearson; ma trận correlation giữa **inputs** để phát hiện **collinearity** (ví dụ pressure và time thường được chỉnh cùng nhau; pad life tương quan với thời gian lịch).
- **Partial correlation** kiểm soát machine và pad life.
- Tính **VIF** cho mô hình hồi quy; VIF > 5–10 → biến không tách được.

### B4.4 Regression analysis
- **Linear mixed-effects model**: Y (DO, ExDO) = β0 + β·X (pressure, time, speed, FPSR, pad life, removal) + (1 | Machine) + (1 | Pad_ID) + ε — machine và pad là **random effects**.
- Thêm term bậc 2 cho biến nghi phi tuyến (pad life, pressure).
- Với NG rate: **logistic regression** (hoặc binomial GLMM).
- Mô hình dự đoán phi tuyến (Random Forest/Gradient Boosting) **chỉ để khám phá** (feature importance, partial dependence), không dùng kết luận nhân quả.

### B4.5 Interaction analysis
- Interaction terms (pressure × pad life, FPSR × time...) trong mixed model; interaction plot theo strata.
- Lưu ý: dữ liệu lịch sử thường không phủ đủ không gian tham số → interaction không ước lượng được tin cậy → chuyển sang DOE.

### B4.6 Machine-to-machine comparison
- Boxplot DO/ExDO theo machine (cùng product, cùng pad-life bin); ANOVA/Kruskal–Wallis; **variance components** (between-machine vs within-machine).
- So sánh program thực tế giữa máy (có thể khác nhau do tinh chỉnh) — nếu khác, machine bị confound với program.

### B4.7 Pad-life effect
- Trend chart DO vs pad life từng machine (LOESS smoothing); xác định break-in và end-of-life; change-point detection.
- Phân tích theo **từng pad** (mỗi pad một đường cong) → hiệu ứng pad life within-pad, loại bỏ khác biệt between-pad.

### B4.8 Statistical visualization
Scatter matrix; boxplot theo machine/pad-life bin; trend chart theo thời gian với marker sự kiện (thay pad, dressing, đổi program); heatmap correlation; partial dependence plots; control chart (I-MR/X̄-S) cho DO.

### B4.9 Correlation ≠ causation — các confounder cần kiểm soát
| Confounder | Ví dụ |
|---|---|
| **Reverse causality** | Kỹ sư thay đổi program **vì** DO xấu → dữ liệu cho thấy "program X đi kèm DO xấu" |
| Pad life | Tương quan với thời gian, RR và edge |
| Machine | Máy khác nhau có program, pad, maintenance khác nhau |
| Incoming quality | Edge/shape từ công đoạn trước thay đổi theo thời gian |
| Slurry lot/life | Ảnh hưởng RR và edge |
| Measurement drift | Thay đổi thiết bị/recipe đo |
| Selection bias | Chỉ lot đạt mới được đo đầy đủ |

⇒ Historical analysis dùng để **tạo giả thuyết và chọn factor/level cho DOE**, không dùng để chốt countermeasure.

---

## B5. Thiết kế Test Matrix

### B5.1 So sánh phương pháp

| Tiêu chí | OFAT | Full Factorial | Fractional Factorial | RSM (CCD/Box-Behnken) |
|---|---|---|---|---|
| Số run (k factor 2 mức) | k+1 (nhưng cần nhiều replicate) | 2^k | 2^(k−p) | ~ 2^k + 2k + center (CCD); BBD ít hơn với 3 factor |
| Phát hiện interaction | Không | Đầy đủ | Tùy resolution (Res IV: main effect sạch, 2FI bị alias với nhau) | Có (bậc 2) |
| Phát hiện curvature | Hạn chế | Cần center point | Cần center point | Có |
| Statistical efficiency | Thấp | Cao | Cao (cho screening) | Cao (cho tối ưu) |
| Rủi ro quality | Thấp mỗi bước | Có run ở "góc" | Có run ở "góc" | Có điểm axial vượt khoảng (CCD) — dùng face-centered hoặc BBD để giữ trong vùng an toàn |
| Phù hợp khi | Kiểm tra an toàn ban đầu, 1 factor chính | ≤3–4 factor, đủ máy/thời gian | 4–6 factor, screening | 2–3 factor quan trọng đã biết |

**Đề xuất [E]:**
1. **Safety/feasibility check (OFAT nhỏ):** xác nhận mỗi factor ở mức dự kiến không gây vấn đề máy/quality (vỡ disk, alarm, defect).
2. **Screening DOE:** 2^(4−1) Resolution IV (pressure, time hoặc removal target, speed, FPSR) + **center points (≥3)**, blocking theo machine/pad-life window. Nếu thêm pad life như factor → xem split-plot.
3. **Optimization DOE:** RSM (face-centered CCD hoặc Box-Behnken) cho 2–3 factor quan trọng nhất từ screening.
4. **Confirmation runs** tại điều kiện tối ưu trên nhiều máy và pad life (B7).

### B5.2 Cấu trúc test matrix (khung — chưa điền giá trị)

> **Không đưa giá trị cụ thể** khi chưa có current condition và giới hạn an toàn. Quy tắc chọn level: Level(−/+) = Current ± Δ, với Δ đủ lớn để tạo hiệu ứng vượt sai số đo (≥ ~2–3 × σ_measurement của response chính, ước lượng từ dữ liệu lịch sử/pre-test) **và** nằm trong giới hạn an toàn do maker/maintenance xác nhận.

**Screening 2^(4−1) Res IV (D = ABC), 8 run + 3–4 center points / block**

| Run | A: Pressure | B: Time (hoặc Removal target) | C: Speed | D: FPSR (=ABC) |
|---|---|---|---|---|
| 1 | − | − | − | − |
| 2 | + | − | − | + |
| 3 | − | + | − | + |
| 4 | + | + | − | − |
| 5 | − | − | + | + |
| 6 | + | − | + | − |
| 7 | − | + | + | − |
| 8 | + | + | + | + |
| C1–C3 | 0 (=Current) | 0 | 0 | 0 |

*(Aliasing Res IV: AB=CD, AC=BD, AD=BC — các 2FI bị alias theo cặp; giải alias bằng foldover nếu cần.)*

| Thành phần | Đề xuất |
|---|---|
| Reference condition | Center point = current production condition (chạy lặp, phân bố đều theo thời gian để theo dõi drift) |
| Replicates | Đơn vị thí nghiệm = **batch**; số replicate theo công thức cỡ mẫu với σ_between-batch từ dữ liệu lịch sử; đo nhiều disk/batch (vị trí carrier khác nhau) làm subsample |
| Randomization | Ngẫu nhiên thứ tự run trong block; nếu factor khó đổi (pad, máy) → split-plot (whole plot = machine/pad window) |
| Blocking | Block = machine hoặc pad-life window; mỗi block chứa center points |
| QC sampling | Disk ở các vị trí carrier xác định trước (ví dụ mỗi carrier 1 disk, xoay vòng vị trí); đo **incoming** edge của chính các disk đó nếu có thể (paired) |
| Evaluation criteria | Xem B6/B7 |

### B5.3 Screening vs Optimization DOE
| | Screening DOE | Optimization DOE |
|---|---|---|
| Mục tiêu | Tìm factor quan trọng | Tìm điều kiện tối ưu & operating window |
| Số factor | Nhiều (4–6) | Ít (2–3) |
| Level | 2 (+ center) | 3–5 |
| Mô hình | Main effects (+ một số 2FI) | Bậc 2 (curvature, interaction) |
| Range | Rộng (trong giới hạn an toàn) | Hẹp quanh vùng hứa hẹn |
| Output | Pareto/half-normal plot của effects | Response surface, contour, desirability |

---

## B6. Phương pháp đánh giá Edge Quality

### B6.1 Chỉ tiêu thống kê cho ExDO, DO, Edge profile
| Chỉ tiêu | Ý nghĩa / cách tính |
|---|---|
| Mean | Vị trí trung tâm (so target) |
| Standard deviation | Total; tách **within-batch**, **between-batch**, **within-machine**, **between-machine** bằng variance components (nested ANOVA / mixed model) |
| Range | Max − min trong batch (dễ dùng ở shop floor) |
| Distribution | Histogram + normality check; DO thường lệch (skewed) → dùng percentiles (P95) |
| NG rate | Tỷ lệ ngoài spec; CI theo Wilson/Clopper–Pearson |
| Capability | Cp/Cpk (nếu gần chuẩn) hoặc Ppk/percentile-based |
| Edge profile | Đặc trưng hóa bằng vài tham số (roll-off height tại r₁, slope, vị trí bắt đầu roll-off) hoặc toàn bộ đường cong (functional data / PCA trên profile) |

Đồng thời: stock removal, polishing rate, cycle time, capacity (disk/giờ/máy) cho mỗi điều kiện.

### B6.2 Biểu đồ và cách đọc
| Biểu đồ | Dùng để | Cách đọc |
|---|---|---|
| Boxplot | So sánh phân bố giữa điều kiện/máy | Median, IQR, outlier; khác biệt median + chồng lấn hộp |
| Trend chart | Theo dõi theo thời gian/pad life | Drift, step change sau sự kiện |
| Scatter plot | Quan hệ 2 biến (DO vs removal) | Hình dạng quan hệ, phân màu theo máy để thấy confounding |
| Main effects plot | Hiệu ứng trung bình mỗi factor | Độ dốc lớn = ảnh hưởng lớn; so với center point để thấy curvature |
| Interaction plot | Tương tác 2 factor | Đường không song song = interaction |
| Pareto / half-normal of effects | Chọn factor quan trọng (screening) | Effects lệch khỏi đường thẳng = có ý nghĩa |
| Response surface / contour | Vùng tối ưu | Overlay contour của DO, variation, RR, capacity → vùng chung thỏa mãn (**overlay plot = operating window**) |
| Control chart | Validation & giám sát | Điểm ngoài giới hạn/rule Western Electric → mất ổn định |

---

## B7. Chiến lược tối ưu hóa đa mục tiêu

### B7.1 Phương pháp
1. **Mô hình hóa từng response** từ RSM: DO_mean, DO_SD (dual response: mô hình cả mean và log(SD)), RR, cycle time/capacity.
2. **Desirability function (Derringer–Suich):** mỗi response → d_i ∈ [0,1] (DO, SD: smaller-the-better; RR: larger hoặc target; capacity: larger); D = (∏ d_i^{w_i})^{1/Σw_i}; trọng số w_i do quản lý xác định.
3. **Pareto front:** trình bày trade-off quality vs capacity cho quản lý chọn điểm thay vì chỉ một "tối ưu".
4. **Robust design:** chọn điều kiện mà response **ít nhạy** với noise factors (pad life, machine) — dùng interaction control × noise từ DOE (factor điều khiển làm phẳng hiệu ứng pad life = robust).

### B7.2 Xác định
| Hạng mục | Cách xác định |
|---|---|
| Optimal operating window | Overlay contour: vùng mà tất cả response đạt spec với khoảng an toàn (dùng **prediction interval**, không chỉ giá trị dự đoán) |
| Robust process condition | Điểm trong window có gradient nhỏ (ít nhạy với sai lệch setpoint) và ít nhạy với pad life/machine |
| Quality vs capacity trade-off | Pareto front; lượng hóa "mỗi 1 đơn vị cải thiện DO tốn bao nhiêu % capacity" |
| Process validation criteria | Cpk/Ppk ≥ mục tiêu nội bộ; NG rate không kém; RR, defect không kém (non-inferiority); ổn định control chart trong thời gian xác định |

### B7.3 Kế hoạch xác nhận (Validation)
| Giai đoạn | Phạm vi | Tiêu chí |
|---|---|---|
| V1 — Confirmation | Máy test DOE, cùng pad window | Kết quả nằm trong prediction interval của mô hình |
| V2 — Different machines | ≥2–3 máy khác (khác type nếu áp dụng) | Hiệu ứng cải thiện cùng chiều; between-machine variance không tăng |
| V3 — Different pad-life | Pad mới / giữa / cuối đời | Không vi phạm spec ở bất kỳ giai đoạn nào; xác định có cần bù theo pad life |
| V4 — Different production periods | Nhiều tuần, nhiều lot slurry/incoming | Control chart ổn định; Cpk đạt |
| V5 — Release | Change control (4M), cập nhật program, SOP, đào tạo | Phê duyệt quản lý |
