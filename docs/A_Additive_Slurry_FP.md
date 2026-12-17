# TOPIC A — STUDY ADDITIVE SLURRY FP (Technical Review)

> Phần của bộ tài liệu R&D FP. Xem [00_Executive_Summary_and_Actions.md](00_Executive_Summary_and_Actions.md) để biết Executive Summary, kế hoạch triển khai, danh sách dữ liệu cần cung cấp và danh mục tài liệu tham khảo [R#].

## Quy ước phân loại mức độ bằng chứng

| Ký hiệu | Ý nghĩa |
|---|---|
| **[K]** | Kiến thức khoa học đã được xác lập (giáo trình colloid/surface chemistry, hóa vô cơ, CMP cơ bản) |
| **[L]** | Kết luận có bằng chứng từ tài liệu nghiên cứu / patent (có số tham chiếu [R#]) |
| **[H]** | Giả thuyết kỹ thuật — hợp lý về cơ chế nhưng chưa được xác nhận cho điều kiện HOYA |
| **[E]** | Đề xuất cần xác nhận bằng thí nghiệm trước khi áp dụng |

**Điểm chưa biết quan trọng nhất của Topic A:** abrasive của slurry FP hiện tại là **CeO2 hay colloidal SiO2** (hoặc FP gồm nhiều step với cả hai). Phần lớn cơ chế của SHMP/PAA/H2O2 phụ thuộc trực tiếp vào điều này, nên mọi phân tích dưới đây được trình bày cho **cả hai trường hợp**, và xếp hạng cuối cùng là **xếp hạng có điều kiện**.

---

## A0. Nền tảng khoa học chung (Scientific background)

### A0.1 Cơ chế polishing glass bằng CeO2

- **[L]** Cook (1990) [R1] đề xuất mô hình "chemical tooth": CeO2 hình thành liên kết hóa học với bề mặt silicate (Ce–O–Si), phần glass bị "xé" khỏi bề mặt khi hạt di chuyển; tốc độ phụ thuộc vào hóa học bề mặt (hydrat hóa lớp bề mặt glass, độ hòa tan, điểm IEP của abrasive) chứ không chỉ độ cứng.
- **[L]** Hoshino et al. (2001) [R2] (Hitachi Chemical): SiO2 phản ứng với CeO2 tạo nhiều liên kết Si–O–Ce; vật liệu bị loại bỏ dạng **lump** (cụm) chứ không phải monomer Si(OH)4.
- **[L]** Vai trò của Ce3+ bề mặt còn đang tranh luận: nhiều nghiên cứu cho rằng tỷ lệ Ce3+ cao hơn → removal rate cao hơn (ví dụ [R6]), trong khi Netzband & Dunn (2019) [R5] lập luận rằng đối với removal SiO2 qua phản ứng condensation, mật độ Ce3+ không quyết định tốc độ; họ cũng báo cáo **surfactant làm giảm tỷ lệ Ce3+/Ce4+** và **H2O2 có thể tăng hoặc giảm tỷ lệ này tùy nồng độ**.
- **Hệ quả thực tế [H]:** bất kỳ phụ gia nào **hấp phụ mạnh lên bề mặt CeO2** (phosphate, carboxylate) đều có khả năng *vừa* cải thiện dispersion *vừa* che chắn chính các site hóa học tạo nên "chemical tooth". Đây là trade-off trung tâm của Topic A.

### A0.2 Cơ chế polishing glass bằng colloidal SiO2

- **[K]** Colloidal silica thường dùng ở pH kiềm hoặc acid tùy công thức; bề mặt SiO2 mang điện âm ở pH > ~2–3 (IEP silica ~2). Removal phụ thuộc vào hydrat hóa/hòa tan bề mặt glass và tác động cơ học của hạt mềm.
- **[K]** Phụ gia anion (phosphate, polyacrylate) hấp phụ **yếu** lên silica ở pH trung tính–kiềm do lực đẩy tĩnh điện → hiệu quả "dispersant" kinh điển kém hơn nhiều so với trên CeO2. Vai trò khả dĩ chủ yếu: chelation ion đa hóa trị (Ca2+, Mg2+, Al3+... từ nước hoặc từ glass bị hòa tan), điều chỉnh ionic strength, tương tác với bề mặt glass.

### A0.3 Ổn định keo (DLVO và mở rộng)

- **[K]** DLVO: năng lượng tương tác = van der Waals attraction + electric double layer repulsion. Độ dày double layer (Debye length) giảm khi ionic strength tăng (κ⁻¹ ≈ 0.304/√I nm với I tính bằng mol/L cho dung dịch 1:1 ở 25 °C).
- **[K]** Quy tắc thực nghiệm: |zeta| > ~30 mV thường tương ứng với ổn định tĩnh điện tốt; tuy nhiên **zeta chỉ là chỉ số gián tiếp**, không đủ để kết luận khi có polymer (electrosteric) hoặc khi ionic strength thay đổi.
- **[K]** Electrosteric stabilization: polymer mang điện hấp phụ tạo cả lực đẩy tĩnh điện và lực đẩy không gian (steric) — ít nhạy với ionic strength hơn so với thuần tĩnh điện.
- **[K]** Các cơ chế mất ổn định cần nhớ: (1) charge neutralization (gần IEP); (2) double-layer compression (ionic strength cao); (3) **bridging flocculation** (polymer Mw cao, độ phủ bề mặt thấp); (4) **depletion flocculation** (polymer tự do không hấp phụ nồng độ cao); (5) ion đa hóa trị tạo cầu nối (Ca2+–phosphate/carboxylate); (6) patch/charge heterogeneity khi độ phủ chưa đủ.

---

## A1. Cơ chế khoa học từng phụ gia

### A1.1 SHMP — Sodium Hexametaphosphate

#### (1) Cấu trúc và tính chất hóa học
- **[K]** SHMP thương mại ("Graham's salt") thực chất là **hỗn hợp polyphosphate mạch thẳng (NaPO3)n** với n phân bố rộng (không phải hexamer vòng tinh khiết như tên gọi). Mỗi đơn vị PO3⁻ mang một điện tích âm → polyanion mạnh, ion hóa gần như hoàn toàn trong khoảng pH sử dụng.
- **[K]** Là sequestrant mạnh đối với Ca2+, Mg2+ và nhiều ion kim loại đa hóa trị.
- **[K]** **Không bền thủy phân**: polyphosphate thủy phân dần thành pyrophosphate và orthophosphate; tốc độ tăng mạnh khi **pH thấp, nhiệt độ cao**, và có ion kim loại xúc tác. Dung dịch stock SHMP vì vậy **có tuổi thọ giới hạn** — đây là biến gây nhiễu quan trọng trong thí nghiệm.
- **[K]** Hòa tan làm pH dung dịch hơi acid đến trung tính (tùy grade; cần đo thực tế với lot sử dụng).

#### (2) Cơ chế trong polishing slurry
- **[L]** SHMP là dispersant được sử dụng phổ biến trong ceria polishing slurry; nghiên cứu trên slurry La–Ce [R3] báo cáo SHMP **tăng |zeta|**, tăng ổn định tĩnh điện và giảm aggregation; tác giả quy cơ chế cho **complexation** với bề mặt hạt.
- **[K/L]** Cơ chế chính: **specific adsorption** (inner-sphere complexation) của nhóm phosphate lên site kim loại bề mặt (Ce–O–P) → đảo/tăng điện tích âm → **electrostatic stabilization**. Polyphosphate mạch dài còn có thể đóng góp một phần steric rất nhỏ (chuỗi ngắn, gần như không đáng kể so với polymer).

#### (3) Tương tác với abrasive
| Abrasive | Tương tác | Phân loại |
|---|---|---|
| **CeO2** | Hấp phụ mạnh (ái lực Ce–phosphate cao; CePO4 rất ít tan). Làm dịch chuyển IEP của ceria về pH thấp, bề mặt chuyển âm mạnh. | [K] cho ái lực Ce–PO4; [L] cho hiệu ứng zeta trên slurry ceria [R3] |
| **SiO2** | Hấp phụ yếu ở pH > IEP silica (cả hai đều âm). Ảnh hưởng chủ yếu qua ionic strength và chelation ion đa hóa trị. | [K] |
| **Glass surface (aluminosilicate)** | Có thể hấp phụ lên site Al/kim loại kiềm thổ trên bề mặt glass; có thể chelate ion được leach ra. | [H] — cần kiểm chứng với thành phần glass thực tế |

#### (4)(5) Surface charge & zeta potential
- **[K]** Ceria trần có IEP thường báo cáo trong khoảng pH ~6–8 (phụ thuộc phương pháp tổng hợp, tạp chất, nung). Ở pH FP gần IEP, slurry ceria không phụ gia dễ aggregation.
- **[L]** SHMP làm zeta âm hơn [R3]. Đường cong zeta–dosage điển hình [K]: |zeta| tăng nhanh rồi **plateau** khi bề mặt bão hòa; vượt plateau thì SHMP dư chỉ còn tăng ionic strength.

#### (6) Particle aggregation — các điều kiện có thể gây **flocculation**
| Điều kiện | Cơ chế | Phân loại |
|---|---|---|
| Dosage thấp (độ phủ chưa đủ) tại pH gần IEP | Charge neutralization / patch heterogeneity: hạt gần trung hòa điện | [K] |
| Overdose | SHMP dư + Na⁺ counter-ion → ionic strength tăng → nén double layer | [K] |
| Có Ca2+/Mg2+ (nước kém, glass leach, nước làm mát) | Cầu nối cation đa hóa trị giữa các hạt mang phosphate; có thể kết tủa Ca-phosphate | [K]; mức độ trong slurry HOYA: [H] |
| Thủy phân theo thời gian / nhiệt độ | Polyphosphate → ortho/pyrophosphate (hiệu quả dispersant kém hơn) → mất ổn định dần | [K]; tốc độ trong slurry: [E] |
| pH giảm mạnh (acid) | Tăng tốc thủy phân và proton hóa | [K] |
| Slurry recirculation lâu, nhiễm glass debris | Debris + ion leach thay đổi hóa học slurry | [H] |

#### (7) Sedimentation
- **[K]** Hạt được dispersed tốt lắng chậm (theo Stokes cho từng hạt), nhưng tạo **sediment đặc, khó redisperse (hard cake)**. Đây là điểm cần chú ý: SHMP có thể làm sedimentation *chậm hơn* nhưng *cake cứng hơn* — với hệ tuần hoàn và tank có vùng chết, hard cake có thể là rủi ro thực tế. **[E]**

#### (8) Ảnh hưởng của pH
- **[K]** pH quyết định: điện tích bề mặt ceria (so với IEP), mức hấp phụ phosphate (thường hấp phụ anion mạnh hơn khi bề mặt dương hơn, tức pH thấp hơn), và tốc độ thủy phân polyphosphate.
- **[L]** [R3] báo cáo kết quả polishing K9 glass ở pH 6 và pH 11 với Ra thấp — cho thấy SHMP có thể hoạt động trên khoảng pH rộng trong hệ đó (không được ngoại suy trực tiếp cho glass HDD).

#### (9) Ảnh hưởng của concentration
- **[K]** Quan hệ không tuyến tính: thiếu → flocculation; đủ → ổn định tốt nhất; dư → ionic strength tăng, hấp phụ thêm lên glass, che phủ site hoạt tính, tăng tải phosphate trong nước thải.
- Cơ sở đúng để biểu diễn dosage là **mg SHMP (active) / g abrasive** hoặc **mg/m² bề mặt abrasive** — không phải %wt trên tổng slurry (xem A3).

#### (10) Khả năng thay đổi polishing rate & (11) surface quality
- **Tại sao SHMP cải thiện dispersion nhưng có thể làm giảm polishing performance?** (câu hỏi trọng tâm)

| # | Cơ chế | Phân loại |
|---|---|---|
| 1 | **Site blocking:** phosphate chiếm chính các site Ce bề mặt tham gia tạo liên kết Ce–O–Si (chemical tooth theo [R1][R2]) → giảm thành phần hóa học của removal | [H] mạnh, phù hợp với cơ chế [R1][R2]; tương tự hiện tượng surfactant làm giảm Ce3+/Ce4+ [R5] |
| 2 | **Electrostatic repulsion hạt–glass:** ceria phủ phosphate mang điện âm mạnh; bề mặt glass cũng âm ở pH FP → giảm tần suất/độ bền contact hạt–glass | [K] về điện tích; mức ảnh hưởng tới RR: [H] |
| 3 | **Phosphate hấp phụ lên glass** tạo lớp passivation hoặc thay đổi lớp hydrat hóa bề mặt | [H] |
| 4 | **Mất "effective agglomerate":** một phần removal có thể đến từ agglomerate mềm; dispersion quá tốt làm giảm kích thước hiệu dụng → giảm RR (nhưng có thể giảm defect/scratch) | [H] |
| 5 | **Overdose → ionic strength cao** → flocculation ngược → hạt lớn → scratch | [K] cơ chế; [E] ngưỡng |

- **Hàm ý thiết kế:** tồn tại một **cửa sổ dosage** (đủ để ổn định nhưng không che phủ quá mức). Không được giả định "càng nhiều SHMP càng tốt". **[E]**
- Lợi ích tiềm năng cho surface quality [H]: giảm agglomerate lớn → giảm scratch/micro-defect; giảm hard deposit trên pad. Rủi ro [H]: residue phosphate trên bề mặt sau cleaning; tương tác với chemistry cleaning downstream.

#### (12) Tương thích
- CeO2: cao về cơ chế, đã được dùng trong thực tế [L][R3]. SiO2: tương thích hóa học nhưng **hiệu quả dispersant không rõ** [K/H].

#### (13) Rủi ro hóa học / tác dụng phụ
- Thủy phân → hiệu quả giảm theo slurry life [K].
- Phosphate trong nước thải (quy định môi trường, xử lý nước) [K] — cần kiểm tra với EHS.
- Có thể ảnh hưởng hệ thống slurry recycle/filtration (thay đổi khả năng lọc, hard cake) [H].
- Na⁺ bổ sung — với glass HDD, ion kiềm trên bề mặt có thể liên quan đến chemical strengthening/cleanliness downstream [H — cần ý kiến bộ phận chất lượng].

---

### A1.2 PAA — Polyacrylic Acid (và sample "Actos")

#### (1) Cấu trúc và tính chất
- **[K]** –[CH2–CH(COOH)]n–; polyelectrolyte yếu. pKa monomer-like ~4.5, nhưng **pKa biểu kiến của polymer trải rộng (khoảng 4–6+)** và tăng theo mức độ ion hóa do tương tác tĩnh điện giữa các nhóm lân cận.
- **[K]** Tồn tại ở dạng acid (PAA) hoặc muối (Na-PAA, NH4-PAA). Mức trung hòa quyết định pH sản phẩm và ionic strength đưa vào slurry.
- **[K]** Molecular weight (Mw) quyết định chức năng: Mw thấp (vài nghìn – vài chục nghìn) → **dispersant**; Mw rất cao (≥10⁵–10⁶) → **flocculant/thickener**. Giới hạn chính xác phụ thuộc hệ, **không được áp ngưỡng cố định cho slurry HOYA**.

#### (2) Cơ chế trong slurry
- **[K/L]** Hấp phụ lên ceria qua (a) complexation carboxylate–Ce, (b) hút tĩnh điện khi ceria dương (pH < IEP), (c) liên kết hydro ở pH thấp. Sau hấp phụ, các đoạn loop/tail mang điện âm tạo **electrosteric stabilization**.
- **[L]** Sehgal et al. (2005) [R4]: PAA mạch ngắn thêm vào ceria sol ở pH thấp gây kết tủa; khi tăng pH, hệ **tự redisperse** thành dung dịch hạt đơn; ước tính ~40–50 chuỗi polymer/hạt cho huyền phù ổn định — minh họa rõ **tính phụ thuộc pH và thứ tự trộn (mixing sequence)**.
- **[L]** Trong STI CMP, PAA trên ceria làm điện tích ceria chuyển từ dương sang âm và cải thiện dispersion [R8]; Mw và nồng độ PAA điều chỉnh selectivity oxide/nitride, Mw cao làm giảm lượng removal [R7]. Một nghiên cứu khác cho thấy làm giảm Mw polyacid (photo-degradation) cải thiện removal rate của ceria slurry [R6].

#### (3) Ionization theo pH
| Vùng pH | Trạng thái PAA | Hệ quả |
|---|---|---|
| pH < ~4 | Phần lớn không ion hóa, cuộn chặt, hấp phụ qua H-bond | Có thể gây kết tụ/kết tủa với ceria [L][R4] |
| pH ~4–7 | Ion hóa tăng dần; ceria còn dương (nếu dưới IEP) → hấp phụ mạnh | Vùng hấp phụ hiệu quả, nhưng thứ tự trộn quan trọng |
| pH > ~7 | Ion hóa cao, chuỗi duỗi; ceria gần/âm hơn IEP | Hấp phụ giảm, nhiều polymer tự do → nguy cơ depletion, tăng viscosity |

#### (4) Bridging vs depletion flocculation
- **[K] Bridging:** một chuỗi hấp phụ đồng thời trên ≥2 hạt; xảy ra khi Mw cao và/hoặc **độ phủ thấp** (dosage dưới mức bão hòa), đặc biệt khi thêm polymer cục bộ đậm đặc vào slurry (trộn kém).
- **[K] Depletion:** polymer **không hấp phụ** dư trong dung dịch tạo áp suất thẩm thấu đẩy các hạt lại gần nhau; xảy ra ở **dosage cao**, đặc biệt khi pH làm giảm hấp phụ.
- ⇒ PAA có **hai vùng mất ổn định ở hai đầu** của trục dosage, khác với SHMP (chủ yếu mất ổn định do ionic strength khi dư).

#### (5) Viscosity
- **[K]** Polymer tự do tăng viscosity dung dịch; tăng theo Mw và nồng độ, mạnh hơn khi chuỗi ion hóa duỗi ra (pH cao, ionic strength thấp). Viscosity tăng → thay đổi lubrication regime tại interface pad–glass (xem Topic B, Stribeck) → **có thể giảm RR và thay đổi edge profile** [H].

#### (6) Polishing rate
- **[L]** Trong ceria CMP, PAA thường **làm giảm removal rate** khi nồng độ tăng (cơ chế passivation/site blocking), được khai thác để tạo selectivity [R7][R8]. Mw thấp hơn ít ức chế hơn [R6][R7].
- **[H]** Với glass FP, PAA có thể giảm RR theo cơ chế tương tự SHMP (site blocking + đẩy tĩnh điện) cộng thêm hiệu ứng lớp polymer trên glass/pad và viscosity.

#### (7) Tương thích CeO2 / SiO2
- CeO2: hấp phụ mạnh, cơ chế rõ [L]. SiO2: hấp phụ yếu ở pH trung tính–kiềm [K]; tác dụng có thể chủ yếu là thay đổi rheology và lớp hấp phụ trên glass/pad [H].

#### (8) So sánh PAA với SHMP
| Khía cạnh | SHMP | PAA |
|---|---|---|
| Bản chất | Polyanion vô cơ mạch ngắn, ion hóa mạnh | Polyelectrolyte hữu cơ yếu, Mw tùy chỉnh |
| Cơ chế ổn định | Chủ yếu electrostatic | Electrosteric |
| Nhạy với ionic strength | Cao | Thấp hơn |
| Nhạy với pH | Trung bình (chủ yếu qua điện tích hạt + thủy phân) | Cao (ionization + hấp phụ) |
| Cơ chế mất ổn định | Thiếu dose, dư dose (ionic strength), Ca2+ bridging, thủy phân | Bridging (Mw cao/dose thấp), depletion (dose cao), pH thấp |
| Viscosity | Ảnh hưởng nhỏ | Có thể đáng kể |
| Chemical stability | Thủy phân theo thời gian | Bền hóa học; nhạy vi sinh (cần biocide?), có thể bị oxy hóa bởi H2O2 |
| Ức chế RR | Có thể (site blocking) | Thường rõ hơn khi dư hoặc Mw cao [L] |
| Tunability | Thấp | Cao (Mw, dạng muối, copolymer) |

#### (9) Sample **Actos** — KHÔNG mặc định là PAA tinh khiết
Các thông tin bắt buộc kiểm tra từ **TDS/SDS/CoA** (và hỏi supplier nếu không có):

| Thông số | Lý do cần | Cách xác minh nếu không có |
|---|---|---|
| Thành phần hóa học (homopolymer acrylic? copolymer acrylic–maleic, acrylic–AMPS/sulfonate, phosphino-terminated?) | Quyết định ái lực hấp phụ, độ nhạy pH, khả năng chelation | FTIR (nhóm COOH/COO⁻, SO3⁻, P–O); hỏi supplier |
| Active content / solids (%) | Quy đổi dose theo active | Sấy khô (gravimetric) theo phương pháp chuẩn của supplier |
| Molecular weight (Mw, Mn, PDI) | Phân biệt dispersant vs flocculant; bridging risk | GPC/SEC (nội bộ hoặc outsource) |
| pH sản phẩm | Đánh giá tác động pH lên slurry | Đo trực tiếp |
| Viscosity sản phẩm | Liên quan Mw và nồng độ | Viscometer |
| Ionic form (acid / Na / NH4 / K salt; mức trung hòa) | Ionic strength đưa vào; tác động pH; NH4 có mùi/bay hơi | TDS; đo conductivity; titration |
| Density | Quy đổi thể tích ↔ khối lượng | Đo |
| Thành phần phụ: biocide/preservative, surfactant, defoamer, residual monomer, chất trung hòa, kim loại (Na, K, Fe, Ca), Cl⁻, SO4²⁻ | Rủi ro defect, nhiễm bẩn ion, residue trên glass | SDS (thành phần nguy hại), ICP-MS / IC nếu cần |
| Khuyến nghị dosage của supplier & ứng dụng mục tiêu | Điểm khởi đầu cho screening range | TDS |
| Shelf life, điều kiện bảo quản, tương thích oxidizer | Kiểm soát lot | TDS/SDS |

---

### A1.3 H2O2 — Hydrogen Peroxide

#### (1) Cấu trúc và tính chất
- **[K]** H–O–O–H; vừa là chất oxy hóa vừa có thể là chất khử (tùy cặp redox). Phân hủy 2H2O2 → 2H2O + O2, được xúc tác bởi bề mặt oxide kim loại, ion kim loại chuyển tiếp, pH kiềm, nhiệt độ, ánh sáng.

#### (2) Oxidation mechanism — vấn đề cốt lõi
- **[K]** Trong semiconductor CMP, H2O2 có ý nghĩa vì có **kim loại cần oxy hóa** (Cu, W...) để tạo lớp oxide/hydroxide mềm dễ loại bỏ.
- **[K]** **Glass aluminosilicate/SiO2 đã ở trạng thái oxy hóa cao nhất** (Si⁴⁺, Al³⁺, ...). H2O2 **không có "đích oxy hóa" trên glass**. Vì vậy cơ chế "oxidizer tăng RR" của metal CMP **không chuyển giao** sang glass FP.

#### (3) Tương tác với CeO2 và Ce3+/Ce4+
- **[K]** Ceria tương tác mạnh với H2O2: có thể hình thành peroxo/hydroperoxo species bề mặt (thường kèm đổi màu ceria sang vàng–cam), và ceria xúc tác phân hủy H2O2. Cặp Ce3+/Ce4+ có thể bị đẩy theo cả hai chiều (H2O2 có thể oxy hóa Ce3+ hoặc khử Ce4+ tùy điều kiện).
- **[L]** Netzband & Dunn (2019) [R5]: H2O2 có thể **tăng hoặc giảm** tỷ lệ Ce3+/Ce4+ **tùy nồng độ**; đồng thời họ lập luận rằng Ce3+ không phải yếu tố quyết định RR với SiO2. Nghiên cứu khác coi Ce3+ cao hơn là có lợi cho RR [R6]. ⇒ **Hướng tác động của H2O2 lên RR glass bằng ceria không thể dự đoán chắc chắn từ tài liệu** — chỉ có thể xác định bằng thí nghiệm.
- **[H]** Peroxo species chiếm site bề mặt ceria có thể làm giảm khả năng tạo Ce–O–Si (site blocking, tương tự phụ gia hấp phụ).

#### (4) Phản ứng với glass surface
- **[K]** Không có phản ứng redox với mạng silicate. Ảnh hưởng gián tiếp (nếu có) qua pH, ionic strength, hoặc oxy hóa tạp chất hữu cơ trên bề mặt [H].

#### (5)(6) Chemical stability & decomposition
- **[K]** Trong slurry chứa ceria, H2O2 sẽ bị **tiêu hao liên tục** (xúc tác bề mặt) → nồng độ thay đổi theo slurry life → khó kiểm soát; sinh **O2 bubble** (foaming, thay đổi tiếp xúc pad, đo lưu lượng sai, áp suất trong bình kín).
- **[K]** Patent CMP ghi nhận H2O2 kém bền dài hạn khi trộn sẵn với slurry, thường phải thêm tại point-of-use [R10].

#### (7) Tương thích với các thành phần khác
- Có thể oxy hóa/cắt mạch polymer hữu cơ (PAA, biocide, surfactant) [K/H] → không nên phối hợp với PAA trong cùng slurry khi chưa kiểm tra.
- Với SHMP: không phản ứng trực tiếp đáng kể [K]; nhưng ion kim loại chelate có thể thay đổi tốc độ phân hủy [H].
- Với colloidal SiO2: H2O2 có thể làm thay đổi ổn định do thay đổi pH/ionic strength; không có cơ chế dispersant [K].

#### (8) Ảnh hưởng tiềm năng đến polishing rate
- **[H]** Có thể tăng, giảm hoặc không đổi (với ceria) — hướng tác động không xác định; với SiO2 abrasive: dự đoán ảnh hưởng nhỏ.

#### (9) Đánh giá: H2O2 có thực sự phù hợp với glass disk FP?
**Kết luận có điều kiện:** H2O2 **không có cơ sở cơ chế trực tiếp** để cải thiện glass FP (không có đích oxy hóa trên glass; không phải dispersant). Lý do duy nhất có cơ sở để thử là **điều chỉnh trạng thái redox bề mặt ceria** — một hướng còn tranh luận trong tài liệu [R5][R6]. Đồng thời H2O2 mang rủi ro: không bền, sinh khí, oxy hóa phụ gia hữu cơ, rủi ro EHS (chất oxy hóa), ăn mòn chi tiết kim loại. ⇒ **Ưu tiên thấp nhất; chỉ thử ở lab scale nếu FP dùng CeO2**, với kiểm soát nồng độ H2O2 theo thời gian (titration KMnO4 hoặc test strip có định lượng).

---

## A2. So sánh các phụ gia (Additive Comparison Matrix)

| # | Tiêu chí | SHMP | PAA / Actos | H2O2 |
|---|---|---|---|---|
| 1 | Chemical mechanism | Specific adsorption phosphate lên site kim loại; sequestrant [K][L] | Adsorption carboxylate (complexation + electrostatic + H-bond) [K][L] | Redox với ceria; xúc tác phân hủy; không phản ứng với glass [K][L] |
| 2 | Dispersion mechanism | Electrostatic | Electrosteric | Không phải dispersant |
| 3 | Cải thiện slurry stability | Cao với CeO2 [L]; không rõ với SiO2 | Cao với CeO2 nếu đúng Mw/dose/pH [L]; không rõ với SiO2 | Không; có thể gây mất ổn định (gas, pH) [H] |
| 4 | Ảnh hưởng pH | Trung bình; pH thấp tăng thủy phân | Cao (ionization, thứ tự trộn) | Phân hủy nhanh hơn ở pH kiềm [K] |
| 5 | Ảnh hưởng concentration | Cửa sổ: thiếu → floc, dư → ionic strength | Hai đầu: bridging (thấp) / depletion + viscosity (cao) | Hướng tác động lên Ce3+ phụ thuộc nồng độ [L] |
| 6 | Tương thích abrasive | CeO2: cao; SiO2: thấp–trung bình | CeO2: cao; SiO2: thấp | CeO2: phản ứng (khó kiểm soát); SiO2: trung tính |
| 7 | Particle size | Giảm agglomerate (khi đúng dose) [L] | Giảm agglomerate (Mw thấp); tăng (Mw cao/bridging) | Không giảm; có thể tăng nếu mất ổn định [H] |
| 8 | Viscosity | Ảnh hưởng nhỏ [K] | Có thể tăng đáng kể [K] | Không đáng kể |
| 9 | Polishing rate | Có thể giảm khi dư (site blocking) [H] | Thường giảm khi dư/Mw cao [L] | Không xác định [L: mâu thuẫn] |
| 10 | Rủi ro surface quality | Residue phosphate; floc khi Ca2+ | Residue hữu cơ; bridging floc → scratch | Bubble, không đồng đều tiếp xúc; oxy hóa phụ gia |
| 11 | Chemical stability | Thủy phân theo thời gian/nhiệt | Bền; nhạy vi sinh, oxy hóa | Kém — tiêu hao liên tục |
| 12 | Khả năng triển khai | Cao (hóa chất phổ biến, rẻ, dạng bột) | Trung bình–cao (phụ thuộc thông tin Actos) | Thấp (point-of-use dosing, EHS) |
| 13 | Chi phí / độ phức tạp | Thấp / thấp | Trung bình / trung bình | Thấp (hóa chất) / cao (kiểm soát) |
| 14 | Mức tin cậy bằng chứng cho glass polishing | Trung bình (có nghiên cứu trên ceria glass polishing [R3]) | Trung bình (nhiều dữ liệu CMP oxide [R4][R6][R7]; ít dữ liệu glass HDD) | Thấp (chủ yếu metal CMP; dữ liệu ceria mâu thuẫn [R5]) |

**Ưu điểm / hạn chế tóm tắt**
- **SHMP** — Ưu: rẻ, cơ chế rõ, đã dùng trong ceria glass polishing. Hạn chế: thủy phân, nhạy Ca2+, có thể giảm RR khi dư, phosphate trong nước thải.
- **PAA/Actos** — Ưu: electrosteric bền với ionic strength, tunable. Hạn chế: thông tin sample chưa đủ, nhạy pH/thứ tự trộn, viscosity, rủi ro bridging/depletion, có thể giảm RR.
- **H2O2** — Ưu: rẻ, không để lại residue. Hạn chế: không có cơ chế lợi ích rõ cho glass, không bền, EHS.

---

## A3. Thiết kế Lab Screening

### A3.1 Nguyên tắc biểu diễn nồng độ (bắt buộc ghi đủ 3 cơ sở)

| Cơ sở | Ký hiệu | Công thức |
|---|---|---|
| Commercial product trên tổng slurry | C_prod (wt%) | m_product / m_slurry × 100 |
| Active chemical trên tổng slurry | C_act (wt%) | C_prod × (active content %) / 100 |
| Active trên abrasive (cơ sở khoa học chính) | D (mg/g abrasive) | m_active (mg) / m_abrasive (g) |
| (Nếu có BET) Active trên diện tích | Γ_dose (mg/m²) | D / SSA (m²/g) |

> **Lý do:** hấp phụ xảy ra trên bề mặt hạt → so sánh giữa các mức dilution/solid content chỉ có ý nghĩa khi dùng D hoặc Γ_dose. Khi slurry bị pha loãng hoặc solid content thay đổi theo slurry life, C_act thay đổi nhưng D có thể không đổi và ngược lại.

### A3.2 Phương pháp xác định concentration range ban đầu (không chọn tùy ý)

Vì chưa có dữ liệu slurry HOYA, đề xuất quy trình **3 bước**:

1. **Thu thập điểm neo:** (a) dosage khuyến nghị trong TDS của supplier; (b) dosage đang có sẵn trong slurry thương mại (hỏi supplier slurry xem đã có dispersant gì — **rất quan trọng: nếu slurry đã chứa phosphate/polyacrylate thì phụ gia thêm vào là "overdose" ngay từ đầu**); (c) dữ liệu tài liệu cho hệ tương tự [R3][R4][R7] — chỉ dùng làm tham khảo bậc độ lớn.
2. **Dose-response titration (pre-screen nhanh):** đo zeta potential (hoặc nếu không có zeta: D50/D90 + sediment volume + viscosity) theo dãy dosage **logarit** (ví dụ 0, ×0.1, ×0.3, ×1, ×3, ×10 so với điểm neo) để tìm **saturation dose D_sat** (điểm |zeta| plateau hoặc D90 thấp nhất).
3. **Screening range chính thức:** bracket quanh D_sat, ví dụ **0, 0.5·D_sat, 1·D_sat, 2·D_sat** (+ 0.25·D_sat nếu phát hiện vùng bridging cho PAA). Các hệ số này là đề xuất cấu trúc thiết kế, **giá trị D_sat phải đo** **[E]**.

Đối với H2O2: dãy nồng độ log tương tự quanh mức thường gặp trong tài liệu CMP (cần tra cứu cụ thể khi thiết kế, không áp trực tiếp), kèm đo nồng độ H2O2 còn lại theo thời gian.

### A3.3 Reference condition và test conditions

| Mã | Điều kiện | Mục đích |
|---|---|---|
| REF-0 | Slurry FP hiện hành, chuẩn bị theo cùng quy trình (cùng dilution, cùng mixing, **thêm nước DI bằng thể tích dung dịch phụ gia**) | Baseline; loại trừ hiệu ứng pha loãng |
| REF-pH | REF-0 chỉnh pH bằng acid/base bằng với pH của mẫu test cao nhất | Tách hiệu ứng pH khỏi hiệu ứng phụ gia |
| REF-IS | REF-0 + NaCl (hoặc NaNO3) cùng ionic strength/conductivity với mẫu SHMP dose cao | Tách hiệu ứng ionic strength khỏi specific adsorption |
| S1–S4 | SHMP tại 4 mức dose | Dose-response SHMP |
| P1–P4 | Actos tại 4 mức dose (sau khi có TDS) | Dose-response PAA |
| H1–H3 | H2O2 tại 3 mức (chỉ nếu abrasive là CeO2) | Thăm dò |
| (tùy chọn) USED | Slurry đã qua máy (slurry life xác định) + phụ gia | Đánh giá trong điều kiện có glass debris |

### A3.4 Chuẩn bị mẫu & Mixing sequence

1. Chuẩn bị **stock solution** phụ gia trong DI water (SHMP: pha mới mỗi ngày thí nghiệm, ghi giờ pha — do thủy phân; Actos: pha theo active content; H2O2: pha ngay trước khi dùng).
2. Khuấy slurry gốc đồng nhất (ghi thời gian, tốc độ; slurry gốc có thể đã lắng trong can).
3. Đo pH, nhiệt độ slurry gốc.
4. Thứ tự trộn chuẩn: **slurry → (nước DI bù) → phụ gia thêm từ từ dưới khuấy → chỉnh pH (nếu protocol yêu cầu) → khuấy ổn định**. Với PAA cần test thêm thứ tự ngược (phụ gia vào nước trước rồi mới thêm slurry) vì [R4] cho thấy thứ tự pH/trộn quyết định trạng thái kết tụ **[E]**.
5. Mixing time: cố định (đề xuất xác định bằng pre-test: đo D50 sau 5/15/30/60 phút khuấy để tìm thời gian đạt ổn định; dùng thời gian đó cho mọi mẫu) **[E]**.
6. Mixing condition: cùng loại cánh khuấy, cùng tốc độ, cùng thể tích, cùng bình chứa; không sonicate trừ khi là bước chủ đích (sonication phá agglomerate, làm sai lệch so với điều kiện máy).

### A3.5 Sampling, đo và tần suất

| Thông số | Phương pháp | Thời điểm đo | Ghi chú |
|---|---|---|---|
| pH | pH meter hiệu chuẩn 2–3 điểm | t0, 1h, 24h, 72h, 7 ngày | Ghi nhiệt độ |
| Conductivity | Conductivity meter | t0, 24h, 7d | Proxy ionic strength |
| PSD (D10, D50, D90, D99 nếu có) | Laser diffraction / DLS (tùy kích thước hạt) | t0, 1h, 24h, 72h, 7d | **Pha loãng bằng dung dịch nền có cùng phụ gia/pH**, không pha bằng DI thuần; cố định thời gian chờ & không sonicate |
| Viscosity | Viscometer (ghi shear rate); nếu có rheometer: flow curve | t0, 24h, 7d | Ghi nhiệt độ ±0.5 °C |
| Zeta potential | Electrophoretic light scattering | t0, 24h | Pha loãng trong supernatant ly tâm của chính mẫu |
| Sedimentation | Ống đong/ống nghiệm cùng kích thước, chụp ảnh định kỳ | 0, 0.5, 1, 2, 4, 8, 24, 48, 72h, 7d | Ghi chiều cao interface & sediment |
| Redispersion | Số lần lật ngược / thời gian lắc chuẩn để đồng nhất | Sau 7d | + đo PSD sau redispersion |
| H2O2 residual (chỉ H) | Titration KMnO4 / iodometric | t0, 1h, 4h, 24h | Theo dõi tiêu hao |

**Replicates:** tối thiểu **3 mẫu độc lập** (chuẩn bị riêng, không phải đo lặp 1 mẫu) cho mỗi điều kiện; mỗi mẫu đo kỹ thuật lặp 3 lần (lấy trung bình). Ước lượng chính xác số replicate sau khi có σ từ pre-test (công thức ở A4). Ngẫu nhiên hóa thứ tự đo giữa các điều kiện.

**Kiểm soát nhiễu:**
| Yếu tố | Biện pháp |
|---|---|
| pH | REF-pH; ghi pH mọi mẫu; quyết định trước: "pH tự do" hay "pH cố định" (nên test cả 2 cho phụ gia lọt vòng 2) |
| Ionic strength | REF-IS; đo conductivity |
| Dilution | Bù nước DI để cùng solid content; xác nhận bằng đo solid content (sấy) |
| Aging | Tất cả mẫu cùng ngày pha, cùng lot slurry, cùng tuổi stock solution |
| Temperature | Phòng có điều hòa; ghi nhiệt độ; bể ổn nhiệt cho viscosity/zeta |
| Mixing | SOP khuấy cố định |

### A3.6 Data recording template (mỗi mẫu một dòng)

```
Sample_ID | Date | Operator | Slurry_lot | Abrasive_type | Solid_content_% (measured) |
Additive | Additive_lot | Active_content_% | Stock_prep_time | C_prod_wt% | C_act_wt% | D_mg/g_abrasive |
Mixing_seq | Mixing_time_min | Mixing_rpm | Temp_C |
t_h | pH | Cond_mS/cm | D10 | D50 | D90 | D99 | Viscosity_mPa.s@shear | Zeta_mV |
H_total_mm | H_interface_mm | H_sediment_mm | Supernatant_clarity(1-5/turbidity) |
Redispersion_count | PSD_after_redisp_D90 | H2O2_residual_% | Photo_file | Remark
```

---

## A4. Phương pháp đánh giá kết quả

### A4.1 Công thức

| Chỉ tiêu | Công thức / định nghĩa |
|---|---|
| Sedimentation rate (initial) | v_s = −dh_interface/dt tại giai đoạn tuyến tính đầu (mm/h), từ hồi quy tuyến tính h(t) |
| Sedimentation index tại t | SI(t) = (H_total − h_interface(t)) / H_total |
| Sediment volume ratio | SVR = H_sediment(final) / H_total (hoặc V_sed/V_total) |
| Redispersibility | RD = số lần lật/giây lắc để đồng nhất; hoặc RD% = D90_after / D90_t0 |
| Thay đổi PSD | ΔD50(t) = D50(t) − D50(t0); tỷ lệ D90/D50 (độ rộng) ; Span = (D90 − D10)/D50 |
| Aggregation ratio | AR(t) = D90(t)/D90_REF(t) |
| Viscosity change | Δη% = (η(t) − η(t0))/η(t0) × 100 |
| Tham chiếu Stokes | v = 2(ρp − ρf)·g·r² / (9η) — dùng để kiểm tra chéo: v_s đo được so với v dự đoán từ D50 và η |

> **Mẹo chẩn đoán:** nếu v_s đo được **thấp hơn nhiều** so với Stokes từ D50/η đo được → có network/gel (hindered settling) hoặc PSD đo bị phá floc khi pha loãng. Nếu **cao hơn nhiều** → hạt thực tế trong slurry lớn hơn kết quả PSD (floc bị phá khi đo).

### A4.2 Biểu đồ cần xây dựng
1. Zeta (hoặc D90) vs dosage D (log scale) — tìm D_sat.
2. h_interface vs time (sedimentation curve) cho mọi điều kiện trên cùng trục.
3. D50/D90 vs time (stability over time) — kèm error bar (±1 SD từ 3 replicate).
4. Viscosity vs dosage và vs time.
5. Ma trận "Sedimentation vs Aggregation" (trục x: v_s hoặc SI(24h); trục y: D90 hoặc AR) — phân loại 4 góc phần tư (xem A4.4).
6. Radar/spider chart tổng hợp các chỉ tiêu đã chuẩn hóa cho ứng viên cuối.

### A4.3 Thống kê và so sánh Ref/Test
- So sánh nhiều mức dosage với REF: **one-way ANOVA + Dunnett's test** (so với control).
- Theo thời gian: **two-way ANOVA (dosage × time)** hoặc repeated-measures/mixed model (mẫu là random effect).
- Hiệu ứng pH/ionic strength: so sánh S_high với REF-pH và REF-IS — nếu khác biệt S_high vs REF-IS không có ý nghĩa thống kê → hiệu ứng chỉ do ionic strength, không do specific adsorption.
- Cỡ mẫu: n mỗi nhóm ≈ 2·(z_{1−α/2} + z_{1−β})²·σ²/Δ² (α = 0.05, power 0.8 → (1.96 + 0.84)² ≈ 7.85), với σ từ pre-test và Δ là khác biệt tối thiểu có ý nghĩa kỹ thuật (do HOYA xác định).

### A4.4 Trường hợp "sedimentation thấp nhưng aggregation tăng"

**Hai hiện tượng có thể đồng thời xảy ra [K]:**
1. **Network/gel formation:** ở solid content đủ cao, floc liên kết thành mạng không gian (space-filling network) có yield stress → **cả hệ không lắng** (hoặc lắng rất chậm kiểu "compression settling") dù từng floc rất lớn. Thường gặp với bridging (PAA Mw cao) hoặc gần IEP.
2. **Viscosity tăng:** polymer tự do (PAA) làm η tăng → v_s giảm theo Stokes, che giấu việc hạt đã lớn hơn.
3. **Floc xốp, mật độ hiệu dụng thấp:** floc chứa nhiều nước có (ρ_floc − ρ_f) nhỏ → lắng chậm hơn dự đoán từ kích thước.
4. **Sai lệch đo PSD:** pha loãng/khuấy khi đo phá floc mềm → PSD báo "không đổi" trong khi slurry thực tế đã kết tụ (ngược lại, sedimentation test thấy hành vi của floc).
5. **Hindered settling:** nồng độ hạt cao → lắng tập thể chậm.

**Cách nhận biết:**
| Dấu hiệu | Gợi ý |
|---|---|
| SVR (sediment volume) **lớn**, sediment xốp, dễ redisperse | Flocculated (floc xốp) |
| SVR **nhỏ**, cake cứng, khó redisperse | Dispersed tốt (lắng chậm, xếp chặt) |
| Viscosity tăng + shear-thinning mạnh / có yield stress | Network/gel hoặc polymer tự do |
| D90 tăng khi đo ở dilution thấp hơn hoặc không sonicate, giảm khi sonicate | Floc mềm, reversible |
| Supernatant trong nhanh với interface rõ (zone settling) | Flocculated |
| Supernatant đục kéo dài, không có interface rõ | Dispersed |
| Quan sát kính hiển vi quang học (giọt slurry trên slide) | Trực quan hóa floc |

### A4.5 Tiêu chí lựa chọn additive (lab → machine)

Đề xuất framework (ngưỡng cụ thể do HOYA chốt theo spec/kinh nghiệm):

| Tiêu chí | Loại | Đề xuất cách đặt |
|---|---|---|
| D90 (t = 24h, 72h) | Must | Không lớn hơn REF có ý nghĩa thống kê; ưu tiên giảm |
| Sedimentation | Must | v_s ≤ REF **và** redispersion không kém REF (không hard cake) |
| Viscosity | Must | Δη nằm trong khoảng mà máy/hệ cấp slurry chấp nhận (lấy từ spec hệ thống) |
| pH drift theo 7 ngày | Must | Trong giới hạn spec slurry |
| Stability over time | Want | ΔD90(7d) nhỏ nhất |
| Hiệu ứng không chỉ do pH/IS | Want | Khác biệt có ý nghĩa so với REF-pH và REF-IS |
| Chi phí, EHS, khả năng dosing | Want | Đánh giá định tính |

Ra quyết định bằng **weighted scoring matrix** sau khi qua toàn bộ tiêu chí "Must". Tối đa **1–2 ứng viên** đi tiếp lên máy (A5).

---

## A5. Polishing Performance Test trên FP machine

### A5.1 Nguyên tắc tách biệt ảnh hưởng của additive

| Nguồn nhiễu | Cách kiểm soát |
|---|---|
| Machine | Dùng **cùng máy** cho Ref và Test (paired); nếu nhiều máy, mỗi máy là một **block** chạy cả Ref và Test |
| Pad condition | Chạy trong **cùng cửa sổ pad life** đã xác định (ví dụ giữa đời pad, tránh giai đoạn break-in và cuối đời); ghi dressing; dùng thiết kế **A-B-A** (Ref–Test–Ref) để phát hiện drift |
| Slurry life | Bắt đầu cả Ref & Test với slurry mới (hoặc cùng tuổi); đo pH, solid content, PSD của slurry tuần hoàn theo batch |
| Polishing program | Khóa program (pressure, time, speed, FPSR) — **không** thay đổi program trong test additive |
| Incoming material | Cùng lot từ công đoạn trước; chia lot ngẫu nhiên vào Ref/Test; ghi thickness/edge trước FP |
| Đo lường | Cùng thiết bị đo, cùng operator nếu có thể; MSA trước (Gage R&R) |
| Thời gian/môi trường | Xen kẽ Ref/Test trong cùng ca/ngày |

### A5.2 Test plan

| Hạng mục | Nội dung |
|---|---|
| Reference | Slurry FP hiện hành (có bù DI tương đương) |
| Test | Ứng viên #1 (và #2) tại dose tốt nhất từ lab (+ có thể 1 mức thấp hơn để có dose-response trên máy) |
| Machine selection | Máy có lịch sử ổn định, không có bất thường gần đây, có dữ liệu baseline đầy đủ; ưu tiên máy dễ cách ly hệ slurry (tank riêng) |
| Pad life | Cố định cửa sổ; ghi pad life (số batch/giờ) mỗi run |
| Slurry life | Theo dõi theo batch; nếu slurry tuần hoàn, đánh giá thêm **slurry life test** cho ứng viên cuối (phụ gia có thể suy giảm: SHMP thủy phân, H2O2 phân hủy) |
| Slurry concentration | Giữ solid content giống Ref; đo xác nhận |
| Polishing program | Program sản xuất hiện hành, không đổi |
| Trình tự đề xuất | Pilot nhỏ (1 batch, giám sát chặt) → A-B-A với ≥3 batch mỗi điều kiện (số chính xác theo σ thực tế, công thức A4.3) |
| Response | Stock removal, polishing rate, roughness (Ra/Rq hoặc chỉ tiêu nội bộ), waviness nếu có, edge (ExDO/DO/edge profile — liên kết Topic B), defect inspection (scratch, pit, residue, particle), cleaning performance downstream |
| Quality variation | SD within-batch, between-batch; phân bố theo vị trí carrier |
| Theo dõi slurry | pH, conductivity, PSD, solid content, nhiệt độ tại tank mỗi batch |
| Theo dõi máy | Nhiệt độ platen/slurry, dòng điện motor (proxy friction), lưu lượng slurry |

### A5.3 Tiêu chí Go/No-Go trước khi mở rộng

| # | Tiêu chí | Kiểm định thống kê gợi ý |
|---|---|---|
| G1 | Không có defect mới/tăng defect có ý nghĩa (scratch, residue) | So sánh tỷ lệ (Fisher exact / chi-square); **bất kỳ defect mode mới = No-Go** |
| G2 | Polishing rate: không giảm quá ngưỡng δ_RR do HOYA đặt (vì liên quan capacity) | **Non-inferiority test** (one-sided, biên δ) |
| G3 | Roughness & edge: không kém Ref | Non-inferiority |
| G4 | Có cải thiện ít nhất một mục tiêu (stability, defect, variation) | t-test / F-test (variance) / Levene |
| G5 | Slurry ổn định suốt slurry life (pH, PSD không drift bất thường) | Control chart |
| G6 | EHS, nước thải, cleaning downstream không bị ảnh hưởng | Xác nhận bộ phận liên quan |

---

## A6. Kết luận và đề xuất (xếp hạng có điều kiện)

| Thứ hạng | Nếu FP abrasive = **CeO2** | Nếu FP abrasive = **colloidal SiO2** |
|---|---|---|
| 1 | **SHMP** (cơ chế rõ, đã dùng trong ceria glass polishing [R3], rẻ) — *hoặc* PAA Mw thấp nếu mục tiêu là ổn định bền với ionic strength | **Không phụ gia nào có cơ sở mạnh**; nếu vấn đề là ion đa hóa trị/deposit → SHMP (chức năng chelation) |
| 2 | **PAA/Actos** (tiềm năng cao hơn về tunability nhưng thông tin sample còn thiếu; rủi ro giảm RR, viscosity) | PAA/Actos — chỉ nếu mục tiêu là rheology/lớp hấp phụ trên glass; cơ chế yếu |
| 3 | **H2O2** (cơ chế không rõ, tài liệu mâu thuẫn [R5][R6], rủi ro vận hành) | **H2O2** — không khuyến nghị |

### Bảng chi tiết từng phụ gia

| | SHMP | PAA / Actos | H2O2 |
|---|---|---|---|
| Scientific justification | Phosphate hấp phụ đặc hiệu lên ceria → electrostatic stabilization [K][L] | Electrosteric stabilization; Mw kiểm soát được [K][L] | Chỉ có thể tác động qua redox ceria [L, mâu thuẫn] |
| Expected benefit | Giảm agglomerate, giảm D90, giảm scratch tiềm năng [H] | Ổn định bền hơn với ionic strength/slurry life [H] | Không xác định |
| Potential risk | Giảm RR khi dư; thủy phân; Ca2+ floc; hard cake; phosphate wastewater | Giảm RR; viscosity; bridging/depletion; residue hữu cơ; thông tin thành phần chưa rõ | Phân hủy/khí; oxy hóa phụ gia; EHS; RR không dự đoán được |
| Confidence level | Trung bình | Trung bình–thấp (đến khi có TDS) | Thấp |
| Missing information | Abrasive & dispersant có sẵn trong slurry; pH FP; nước DI/Ca2+; solid content; spec RR | Toàn bộ TDS/SDS Actos (A1.2-9); như SHMP | Abrasive; lý do kỹ thuật ban đầu để đề xuất H2O2 |
| Recommended experiment | Dose titration → 4-level screening + REF-pH/REF-IS → A-B-A trên máy | Như SHMP + test mixing sequence + viscosity + bridging check | Lab-only: 3 mức + H2O2 residual; chỉ lên máy nếu lab cho thấy lợi ích rõ ràng |

> **Lưu ý tổng:** Các phụ gia "cải thiện dispersion" thường đi kèm nguy cơ **giảm RR** (cùng cơ chế hấp phụ lên ceria). Do đó mục tiêu đúng không phải "tối đa hóa dispersion" mà là **"dispersion đủ" ở dose tối thiểu** — dose tối ưu nằm gần D_sat, không phải vượt xa.
