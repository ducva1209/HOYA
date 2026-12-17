# RS-F (FP) — Rà soát dữ liệu thực tế từ Google Drive & hệ quả cho Topic A/B

> Nguồn: thư mục Drive do bạn cung cấp (đọc ngày 2026-12-17). Chỉ trích những gì **có trong file**; mọi diễn giải được gắn nhãn **[K] / [L] / [H] / [E]** như các file khác. Tài liệu này **bổ sung và điều chỉnh** các kết luận "có điều kiện" trong [`A_Additive_Slurry_FP.md`](A_Additive_Slurry_FP.md) và [`B_FP_Program_Edge_Quality.md`](B_FP_Program_Edge_Quality.md).

## 1. Danh sách file đã đọc

| File | Nội dung chính đã dùng |
|---|---|
| `GVW04-I008 Chuan bi va pha bot mai tai RS-F, Rev001.pdf` | Hóa chất slurry/buffer, lọc, pH control, flow rate, slurry life 2 ngày |
| `20260306 Polishing condition at RS-F(VA&VB).xls` | Bảng time vs slurry life theo item; "FP One pass condition" (weight, speed, Koten/Jiten, pad, slurry, buffer, carrier, cooling, dressing) |
| `13.Aug.2026 RS-F VA H10 condition.xlsx` | Program từng step (M code, time, load, LOW/UP/REVO/ROTA rpm) cho H10-GD7S |
| `13.20250505. FP Condition Resume after Holiday.xlsx` | Program VA/VB H10, GG6B, GG665B, WG867B, WG86LB; **H10-N105Z dùng "Additive PC2506C 0.5%" ở pH4** |
| `20260305-FP rule & flow summary.xlsx` | Rule mài lại (SR < 0.3 µm), dressing rule, **"NG Flatness, Ex Dub off" xử lý bằng dressing**, flow dressing new pad theo vùng & nhiệt độ nước |
| `20220923_Update FP cond_DANH DE.xls` | Dressing trouble: "Flatness, Ex Dub off" → D#600 Blocky 601–1200 min, 11 min; lịch sử cải tiến |

Chưa đọc chi tiết: các file resume/condition theo từng item cũ (thư mục `Resume`, `Old`, `HPG1`, `Sample`), các WS GVW04-I009…I013 (bản .doc trùng nội dung PDF), `Time mài slu 40 VA VB.xlsx`. Có thể đọc tiếp khi cần.

## 2. Dữ kiện chính (trích từ file)

### 2.1 Slurry & hóa chất FP (RS-F)
| Hạng mục | Giá trị trong file |
|---|---|
| Abrasive | **SIH-18PH (40%)**; một số điều kiện dùng **DGS-G0901 (40%)** |
| Nồng độ pha | 19.0% (17.9% cho SG8Z) — *chưa rõ là % slurry gốc 40% hay % solid* |
| Lượng/lần pha | 4.275 kg slurry gốc + 0.9 kg (Na2SO4 & buffer) + nước đến 9 kg |
| Buffer | **Citric acid 0.65% + Na3PO4 0.65%**; **Na2SO4 10% dùng 0.50%** (SG8Z không dùng Na2SO4) |
| pH | Điều chỉnh bằng **H2SO4 5%** về **pH 2** (đa số item), **pH 3** (WG667B, WG867B, WG86LB…), **pH 4** (H10-N105Z); spec ±0.1 |
| pH control | Auto refill H2SO4 5% mỗi batch (3–13 ml/batch tùy item); kiểm tra mỗi 4 h; pH thấp hơn spec 0.3 → thay slurry |
| Slurry life | **30 batches (9 L)**, H10 có điều kiện **40 batches**; slurry/buffer pha xong > 2 ngày phải hủy |
| Tuần hoàn | Slurry tuần hoàn trong máy theo slurry life; flow 1.2 ± 0.3 L/min (H6) / 1.6 ± 0.3 L/min (H10) |
| Lọc | Slurry tại máy: XBC01A (1 µm) → 0.1 µm (Entegris/Cobetter); pre-filter mother tank đến 0.1 µm; **buffer/Na2SO4 lọc 0.04 µm (PSP4010V1)** |
| Phụ gia đang dùng | **H10-N105Z (VB): "Additive PC2506C 50 ml (0.5%)", pH4** |
| H2O2 trong khu vực | Carrier được **ngâm H2O2** khi bảo quản > 24 h / sau re-etching (không phải phụ gia slurry) |

### 2.2 Program FP (ví dụ H10-GD7S, HAMAI)
| Step (M code) | Time | Load (kg) | LOW/UP rpm | REVO/ROTA rpm |
|---|---|---|---|---|
| 08 | 0:10 | 100 | 0/0 | 2/−3 |
| 03 | 0:10 | 100 | 15/8 | — |
| 00 (ramp) | 0:10 | 650 | 15/11 (pad > 40 h: 15/8) | — |
| 00 (fixed) | 4:00 (Slu 2–15) / 6:00 (Slu 16–30/40) | 650 | 15/11 (15/8) | — |
| **50 (variable time theo slurry life)** | "---" | 650 | 15/11 (15/8) | — |
| 32 | 2:00 | 650 | 15/11 (15/8) | — |
| 09 | 0:10 | 170 | 8/11 (pad > 40 h VB: 4/8) | — |
| 13 / 00 | 0:10 | 100 (60 ở item khác) | 4/5 | — |

- Weight/sub theo item: **360–650 kg** (OD57: 360; SG8Z: 390; WG86LB: 450; GG665B/SG86LB: 480; GG6B/WG667B/WG867B: 514; H10: 650).
- Speed chính: **Lower/Upper 15/11 rpm**; H10 pad life > 40 h (VB) và OD57: **15/8 rpm**. **Koten/Jiten (Revo/Rota) = 2/−3 rpm** cho mọi item.
- Stock removal target 0.6–1.0 µm, LSL 0.3 µm; sorting thickness diff 0.5–0.7 µm.
- Pad SH02N / SH02N-SG / NP059, lỗ Ø6 hoặc Ø8 × 24 lỗ; pad life 70–100 h (90 ± 10 h).
- Carrier: fixed double carrier, inner EG 0.4–1.0 t, outer SUS 0.45–1.0 t.
- Nhiệt độ: plate full contact 22 °C; trước polishing slurry #1: 23–24 °C; cooling 2.5/5 L/min ("flexible cooling"); slurry #1 off cooling.

### 2.3 Thời gian polishing theo slurry life (bằng chứng suy giảm RR)
Ví dụ trong file (tổng thời gian "Time mài gốc", phút):

| Item / điều kiện | Slu 1 | Slu 2 | Slu 15 | Slu 30 | Slu 40 |
|---|---|---|---|---|---|
| H10-GD7S VA, pad ≤ 40 h | 6.5 | 5.5 | 6.0 | 7.5 | 8.0 |
| H10-GD7S VA, pad > 40 h | 6.5 | 6.5 | 7.0 | 8.5 | 9.0 |
| H10 N105Z (VB) | 4.5 | 6.0 | 9.0 | 12.0 | — |
| GG6B (VB) | 7.0 | 5.5 | 6.5 | 7.5 | — |

- Cùng removal target mà thời gian tăng theo slurry life ⇒ **removal rate hiệu dụng giảm dần theo slurry life**. Ví dụ H10 VA pad ≤ 40 h: từ 5.5 → 8.0 phút (Slu 2 → 40), tức RR hiệu dụng giảm ≈ 30 % nếu removal không đổi (tính thô, chưa trừ các step cố định).
- Pad life > 40 h cần thêm thời gian ⇒ RR giảm theo pad life.
- Slurry #1 có thời gian riêng (off cooling) ⇒ batch đầu có hành vi khác (nhiệt độ/hóa học slurry mới).

### 2.4 Edge/shape trong rule hiện hành
- **"NG Flatness, Ex Dub off"** là trouble mode được xử lý bằng **dressing** (D#600 Blocky, dresser life 601–1200 min, 7–11 min, 100 kg, nước ≥ 8 L/min).
- **Dressing new pad theo vùng** (HAMAI): lần 1 cắt vùng MD (RO 22–24 °C), lần 2 vùng ID (27–28 °C), lần 3 rìa OD (20–21 °C), lần 4 vùng OD (17–18 °C). Rule: "cắt trong nhiều, ngoài ít → giảm nhiệt độ nước RO 18–21 °C; cắt trong ít, ngoài nhiều → tăng 25–28 °C".
- ⇒ Thực tế vận hành đang dùng **nhiệt độ (biến dạng nhiệt của joban/plate) và dressing** để điều khiển **profile pad theo bán kính**, và coi đó là đòn bẩy cho Flatness/Ex Dub-off.

### 2.5 Không tìm thấy trong thư mục
- **Định nghĩa FPSR** (không có từ "FPSR" trong các file đã đọc). → *Đã tìm thấy ở thư mục báo cáo: FPSR = FP Stock Removal (µm), xem `02_RS-F_ExDO_FPSR_Report_Review.md`.*
- **Định nghĩa và dữ liệu đo DO / ExDO / edge profile** (chỉ có cụm "Ex Dub off" trong rule dressing).
- Dữ liệu sản xuất theo batch (SR thực tế, DO, NG rate).
- TDS/SDS của SIH-18PH, DGS-G0901, PC2506C, Actos; dữ liệu SHMP/PAA/H2O2.
- Kích thước máy HAMAI/Fuso (sun/internal gear, platen), số đĩa/batch.

---

## 3. Hệ quả cho Topic A (Additive Slurry FP)

### 3.1 Abrasive gần như chắc chắn là colloidal SiO2 — cần xác nhận
**[H mạnh]** Các dấu hiệu sau phù hợp với **colloidal silica**, không phù hợp với ceria:
1. Slurry vận hành ở **pH 2–4** điều chỉnh bằng H2SO4 (ceria glass polishing thường không chạy ở pH 2).
2. Lọc đến **0.1 µm** ngay tại máy (ceria polishing thường dùng hạt cỡ sub-µm–µm).
3. Hàm lượng "40%" là dạng điển hình của colloidal silica thương mại.
4. Đây là công đoạn final polish với removal target chỉ 0.6–1.0 µm.

→ **Cần TDS của SIH-18PH và DGS-G0901 để xác nhận** (loại hạt, D50, solid %, pH gốc, chất ổn định).

Nếu đúng là colloidal SiO2 ở pH 2–4, các phân tích dành cho CeO2 trong A1 (phosphate–Ce complexation, Ce3+/Ce4+, PAA–ceria) **phần lớn không áp dụng**. Phân tích đúng cần dựa trên các điểm sau:

| Yếu tố | Phân tích cho silica pH 2–4 |
|---|---|
| Ổn định silica | **[K]** Colloidal silica có vùng **ổn định tương đối (metastable) quanh pH ~2** dù gần IEP (giải thích bằng lớp hydrat/silanol), và kém ổn định hơn ở pH trung gian (gel hóa nhanh nhất ở khoảng pH 5–6) (Iler, *The Chemistry of Silica*, 1979). Item chạy pH 3–4 vì vậy có thể nhạy với ionic strength hơn item pH 2 **[H]**. |
| Ionic strength sẵn có | Slurry đã chứa citrate, phosphate, sulfate, Na⁺ (Na3PO4, Na2SO4, H2SO4) → ionic strength đáng kể. Phụ gia ion bổ sung chủ yếu làm tăng thêm ionic strength **[K]**. |
| Phosphate đã có sẵn | Na3PO4 ở pH 2 tồn tại chủ yếu dạng H3PO4/H2PO4⁻ (pKa1 ≈ 2.1) **[K]** → **SHMP không phải "phosphate mới"** trong hệ này. |
| Chelation đã có | Citric acid đã là chelant cho ion đa hóa trị **[K]**. |
| Suy giảm theo slurry life | RR giảm ~30 % theo slurry life (mục 2.3). Cơ chế khả dĩ **[H]**: tích lũy ion leach từ glass (kim loại kiềm, kiềm thổ, Al, silicate hòa tan) trong slurry tuần hoàn; H⁺ bị tiêu thụ (phải refill acid mỗi batch); tăng ionic strength → thay đổi PSD/aggregation; glass debris; pad loading. |

### 3.2 Đánh giá lại ba phụ gia trong điều kiện thực tế (silica, pH 2–4, slurry tuần hoàn)

| Phụ gia | Đánh giá lại | Mức |
|---|---|---|
| **SHMP** | Ở pH 2–4: polyphosphate **thủy phân nhanh hơn trong môi trường acid** [K]; hấp phụ lên silica yếu [K]; phosphate và citrate đã có sẵn → tác dụng dispersant khó xảy ra. Tác dụng còn lại có thể là sequestration ion đa hóa trị leach từ glass [H], nhưng làm tăng thêm Na⁺/ionic strength. Lợi ích dự kiến **thấp**; chi phí thử **rất thấp**. | [K]/[H] |
| **PAA / Actos** | Ở pH 2–3 PAA gần như **không ion hóa** (pKa ~4.5) [K] → mất cơ chế electrosteric. Polymer không ion hóa có nhóm cho/nhận H có thể **hấp phụ lên silanol bằng liên kết hydro ở pH thấp** (đã biết rõ với PEO; với PAA cần kiểm chứng) → nguy cơ **bridging flocculation** của silica [H mạnh]. Rủi ro thực tế: tắc filter 0.1 µm và 0.04 µm, scratch, giảm RR. **Ngoại lệ:** nếu Actos là copolymer có nhóm **sulfonate** (ví dụ AMPS), nhóm này vẫn ion hóa ở pH 2 nên hành vi khác hẳn [K] → **thành phần Actos là yếu tố quyết định**. | [K]/[H] |
| **H2O2** | Không có đích oxy hóa trên glass [K]; không có ceria → không có cơ chế Ce3+/Ce4+. H2O2 tương đối bền ở pH acid [K], nhưng nếu slurry có ion Fe (từ carrier SUS hoặc nhiễm bẩn) thì có thể xảy ra phản ứng Fenton [K] → tạo gốc tự do, không có lợi ích rõ ràng cho polishing. **Không có cơ sở** để kỳ vọng cải thiện. Việc ngâm carrier bằng H2O2 là quy trình khác (vệ sinh/bảo quản), không phải bằng chứng hiệu quả polishing. | [K]/[H] |
| **PC2506C** (đang dùng cho H10-N105Z) | Đây là **tiền lệ nội bộ** về phụ gia trong slurry FP ở pH 4. Cần TDS và lý do áp dụng (kết quả cải thiện gì) → làm reference cho cách đánh giá phụ gia mới. | [E] |

### 3.3 Xếp hạng điều chỉnh (thay cho A6 nếu xác nhận abrasive là colloidal silica)

| Hạng | Phụ gia | Điều kiện |
|---|---|---|
| 1 | **PAA/Actos — chỉ khi TDS cho thấy là polymer anion mạnh (sulfonate/copolymer), Mw thấp** | Nếu Actos là PAA homopolymer dạng acid → hạ xuống hạng 3 (rủi ro bridging ở pH 2–3) |
| 2 | **SHMP** | Lab test rẻ; kỳ vọng thấp; chỉ đánh giá vai trò sequestration theo slurry life |
| 3 | **H2O2** | Không khuyến nghị đưa lên máy khi chưa có giả thuyết cơ chế cụ thể |

> **Điều chỉnh hướng nghiên cứu Topic A [E]:** Bài toán thực tế có dữ liệu rõ ràng nhất là **RR giảm theo slurry life** (mục 2.3), chứ không phải "dispersion" chung chung. Nên định nghĩa lại mục tiêu phụ gia thành: *"duy trì RR/ổn định slurry suốt 30–40 batch"*. Thí nghiệm nền cần làm **trước** khi test phụ gia: **đặc trưng hóa slurry theo slurry life** (Slu 1, 5, 10, 20, 30, 40): pH trước/sau refill, conductivity, solid content, PSD (D50/D90/D99), zeta (nếu có), ion hòa tan (ICP: Na, K, Li, Ca, Mg, Al, Si…), nhiệt độ. Kết quả sẽ cho biết slurry suy giảm do ion, do aggregation hay do debris → chọn phụ gia có cơ chế tương ứng.

### 3.4 Điều chỉnh lab screening (A3) cho hệ thực tế
- Nền thí nghiệm = **slurry RS-F hoàn chỉnh** (SIH-18PH 19% + buffer + Na2SO4 + pH chuẩn của item), **không** dùng slurry gốc pha nước.
- Thêm điều kiện **"used slurry"** (lấy tại Slu 15 và Slu 30) vì đây là trạng thái có vấn đề RR.
- Kiểm tra **khả năng lọc (filterability)**: thời gian/áp suất lọc qua màng 0.1 µm (và 0.04 µm nếu phụ gia đi theo đường buffer) — phụ gia gây tắc filter là No-Go ngay.
- Cố định pH sau khi thêm phụ gia (H2SO4 5%) đúng như vận hành; ghi lượng acid cần dùng (phụ gia có tính đệm sẽ thay đổi lượng refill).
- Nhiệt độ pha 23–24 °C theo WS.

---

## 4. Hệ quả cho Topic B (FP Program → Edge Quality)

### 4.1 Factor thực tế có thể điều chỉnh trong program
| Factor | Giá trị hiện hành | Ghi chú |
|---|---|---|
| Load main step | 360–650 kg (theo item) | Áp suất = load / tổng diện tích disk → cần **số đĩa/batch** và OD/ID |
| Lower rpm | 15 | |
| Upper rpm | 11 (8 cho pad > 40 h ở một số điều kiện) | **Đã được dùng như đòn bẩy theo pad life** |
| Revo / Rota (Koten/Jiten) | 2 / −3 | Quyết định chuyển động carrier |
| Time main step (M00 + M50) | 4–6 min cố định + phần biến thiên theo slurry life | |
| Time M32 | 2–3 min ở full load | Chức năng step cần xác nhận |
| Step cuối low load | 170 kg (8/11 hoặc 4/8 rpm) 10 s; 60–100 kg 4/5 rpm 10 s | Có thể ảnh hưởng bề mặt/edge cuối chu kỳ [H] |
| Cooling / plate temp | 22 °C full contact; cooling 2.5/5 L/min | **Yếu tố chưa có trong danh sách factor ban đầu** |
| Dressing (rank, time, nhiệt độ nước) | Theo rule | **Đã được dùng để xử lý Ex Dub-off** |

> ⚠️ **Mâu thuẫn trong file cần xác nhận:** `13.Aug.2026 RS-F VA H10 condition.xlsx` ghi header "Speed (Lower/Upper) 15/11 RPM" cho **cả** pad ≤ 40 h và pad > 40 h, nhưng bảng step P4–P6 (pad > 40 h) lại ghi UP RPM = 8. Trong file Resume 2025 ghi rõ pad > 40 h = 15/8. Cần chốt giá trị đang chạy thực tế.

### 4.2 Phân tích kinematics minh họa với rpm thực tế [H — phụ thuộc quy ước dấu]
Áp dụng công thức B1.3: v_rel = (ω_c − ω_p)·ẑ×R_c + (ω_s − ω_p)·ẑ×ρ.

**Giả định cần xác nhận:**
- REVO = ω_c (carrier quay quanh tâm máy).
- ROTA = ω_s (carrier tự quay, tuyệt đối).
- Lower platen quay dương (+15).
- Upper platen quay ngược chiều lower (phổ biến ở máy DSP 4-way, nhưng phải kiểm tra với HAMAI).

Định nghĩa chỉ số không thứ nguyên **κ = (ω_s − ω_p)/(ω_c − ω_p)**. |κ| càng lớn thì thành phần vận tốc phụ thuộc vị trí trên carrier (ρ) càng lớn so với thành phần đồng đều; |κ| = 0 cho vận tốc đồng đều.

| Mặt | ω_p (rpm) | ω_c − ω_p | ω_s − ω_p | κ |
|---|---|---|---|---|
| Lower (15) | +15 | −13 | −18 | 1.38 |
| Upper (11, ngược chiều) | −11 | +13 | +8 | 0.62 |
| Upper (8, ngược chiều) | −8 | +10 | +5 | 0.50 |

Diễn giải **[H]**:
1. Với quy ước trên, mặt lower có κ lớn hơn nhiều so với mặt upper. Vì vậy phân bố vận tốc ở hai mặt khác nhau, và **edge profile mặt trên/dưới có thể khác nhau**. Cần đo tách mặt Up/Down.
2. Giảm upper rpm 11 → 8 làm giảm κ của mặt upper (phân bố vận tốc đồng đều hơn) và giảm vận tốc trung bình (giảm RR mặt upper). Đây có thể là cơ chế đằng sau việc dùng 15/8 cho pad > 40 h. **Cần dữ liệu DO/flatness Up/Down để kiểm chứng.**
3. ~~Nếu "FPSR" là tỷ số tốc độ…~~ **Đã loại:** FPSR = FP Stock Removal (µm) theo báo cáo W37/4M. κ chỉ là công cụ phân tích **tỷ số tốc độ**, không liên quan FPSR.
4. Để chuyển κ thành **profile removal theo bán kính disk** cần R_c, vị trí lỗ carrier (ρ), OD/ID disk, kích thước platen (overhang). Các dữ liệu này hiện chưa có.

### 4.3 Bổ sung giả thuyết từ rule vận hành
| Quan sát | Giả thuyết [H] | Kiểm chứng [E] |
|---|---|---|
| Ex Dub-off được xử lý bằng dressing mạnh (dresser cũ, 7–11 min) | Ex Dub-off liên quan đến **trạng thái bề mặt/profile pad** (glazing, độ mở pad, độ phẳng pad theo bán kính), không chỉ do program | Đo DO trước/sau dressing xử lý; ghi dresser life, dressing time |
| Dressing new pad điều chỉnh vùng cắt bằng nhiệt độ nước RO 17–28 °C | **Biến dạng nhiệt của plate** làm thay đổi hình dạng tiếp xúc (lồi/lõm) → phân bố áp suất theo bán kính | Ghi plate temp thực tế theo batch; đưa vào historical analysis như covariate |
| Pad > 40 h dùng upper 8 rpm và thời gian dài hơn | Pad lão hóa làm thay đổi RR và shape; program đang bù theo pad life | Phân tích DO theo pad life × upper rpm |
| Carrier EG 0.4 t cho disk 0.5 t (H10) | Tỷ lệ chiều dày carrier/disk ảnh hưởng mức pad "rebound" quanh mép disk → edge [H; trong DSP wafer đây là yếu tố đã được biết đến] | Ghi carrier type/thickness/life làm covariate |

⇒ **Cập nhật danh sách factor của Topic B**: ngoài Pressure/Time/Speed/FPSR, cần đưa **plate temperature/cooling, dressing (dresser rank, time), carrier thickness/life** vào phân tích lịch sử (covariate) và cân nhắc đưa **upper rpm** (hoặc tỷ số tốc độ) vào screening DOE.

### 4.4 Điều chỉnh DOE đề xuất (B5)
- Factor ứng viên cho screening (giá trị level sẽ chọn khi có safe limits): **A = Load main step**, **B = Upper rpm** (hoặc tỷ số rpm, tức FPSR nếu xác nhận), **C = Revo/Rota** (nếu máy cho phép), **D = Time/removal target**. Pad life (≤ 40 h / > 40 h) làm **block hoặc noise factor**.
- Response bắt buộc tách: **DO/ExDO mặt Up và mặt Down, OD và ID**.
- Covariate ghi nhận: plate temp trước/sau batch, slurry life #, dresser rank & dressing time gần nhất, carrier life.
- Vì RR thay đổi theo slurry life, nên **chạy các điều kiện DOE trong cùng cửa sổ slurry life** (ví dụ Slu 5–15), hoặc đưa slurry life vào làm block.

---

## 5. Dữ liệu còn thiếu — ưu tiên (thay thế mục C ở file 00 cho các mục đã có)

| Ưu tiên | Dữ liệu | Lý do |
|---|---|---|
| **P1** | TDS/SDS: **SIH-18PH, DGS-G0901, PC2506C, Actos** | Xác nhận abrasive và thành phần phụ gia; quyết định toàn bộ Topic A |
| **P1** | Định nghĩa & dữ liệu đo **DO, ExDO** (thiết bị, vị trí, Up/Down, OD/ID, spec) | Response của Topic B |
| **P1** | Định nghĩa **FPSR** (manual HAMAI/Fuso) & ý nghĩa REVO/ROTA, chiều quay upper/lower | Mô hình kinematics |
| P1 | Ý nghĩa các **M code** (08, 03, 00, 50, 32, 09, 13, 05, 55, 30) | Hiểu step nào là polishing chính, step nào là rinse/thickness control |
| P2 | Kích thước máy: sun/internal gear pitch radius, platen ID/OD, carrier OD, vị trí & số lỗ/carrier, số carrier, số disk/batch | Áp suất danh nghĩa và mô phỏng quỹ đạo |
| P2 | Dữ liệu batch (GDIS?): SR, thời gian, pad life, slurry life, plate temp, pH, DO/ExDO, NG theo machine | Historical analysis |
| P2 | Lý do & kết quả khi áp dụng PC2506C cho N105Z; lý do chuyển 15/11 → 15/8 cho pad > 40 h | Tiền lệ nội bộ, dùng để kiểm chứng giả thuyết |
| P3 | Ion hòa tan / conductivity / PSD slurry theo slurry life (nếu đã có) | Cơ chế suy giảm RR |
