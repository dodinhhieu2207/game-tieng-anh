# They're bears! · Unit 6 Lesson 2

Trang sách đã có trong workspace, Lesson Two Grammar and song, dùng nhìn/chỉ, nghe/lặp và tìm mảnh tranh. Dàn ý mới lấy đúng từ vựng, mẫu câu và cách học bằng tranh từ bài học và brief người dùng. Tom, mẹ, tranh, trò chơi và audio là bộ riêng của dự án.

Người dùng chọn HTML + Web Animations. API nền tảng điều khiển lật trang và phản hồi xuất hiện trong DOM, dữ liệu vẫn ở LearningConfig và dùng shell có sẵn. Phaser + HTML (MIT) đã cân nhắc cho camera chuyển động và nhiều vùng kéo thả, nhưng quyết định của người dùng là HTML. Imagegen tạo art gốc. Interaction-design quyết định trình tự nhìn, tự trả lời, mẫu, thử lại. Andika local SIL OFL cho phần chữ của Zoo.

| Hoạt động | Thao tác và mục tiêu | Asset |
| --- | --- | --- |
| Picture Talk | GV cho HS chỉ vào khu. Game hỏi số ít/nhiều tùy cảnh. Trẻ nói trước rồi mở mẫu. | Toàn cảnh đúng số lượng, năm vùng chạm, thẻ nhìn gần. |
| Tom’s Day at the Zoo | Lật bảy tranh, nói tại mỗi điểm dừng. Tùy chọn tìm lại mảnh cảnh gồm nhiễu sai loài hoặc sai số lượng. | Bảy tranh ngang, Tom và mẹ cùng thiết kế, kết truyện có tư thế vẫy tay. |
| Let’s Build a Zoo | Nhìn vé, chọn nhóm đúng số con và đặt vào đúng khu. Mỗi lần đặt xong là một lượt hỏi đáp. | Bản đồ trống, vé và năm sprite alpha có thể nhân bản. |
| One, Many & Buzz | Cùng loài chuyển từ một sang nhiều. Chọn mở đầu câu, tự nói, nghe câu mẫu, nghe /z/, nói lại trọn câu. | Thẻ một/nhiều, ong, chữ s nhấn màu và gạch chân. |

Dạy 4–6 tuổi: nhìn và chỉ, cô làm cặp đầu, chờ 3–5 giây rồi cả lớp/dãy nói lại. Dạy 6–7 tuổi: chọn khung câu, nói với bạn theo cặp, thêm 1–2 câu ngắn vào Journal. /z/ là âm rung cuối của cả năm từ trong brief. Các clip Higgs dùng cùng reference Belinda. Câu mẫu bật chính xác theo mẫu câu; thời gian tô từ lấy từ alignment, cue /z/ là đoạn đầu của Zoo cùng giọng. Không ghi âm hay tự chấm lời trẻ ở bài này. GV nghe xem trẻ giữ đủ khung, khớp số lượng và phát ra âm cuối.

Bộ asset độc lập nằm tại assets/unit6/lesson2/catalog.html và mười thư mục trong brief. Illustrator sources dưới source-art. Ảnh thật có ghi tác giả và giấy phép ở 07_Wildlife_Photographs/credits.json. PNG có chữ dùng Andika, file chỉ tranh để gắn văn bản chỉnh sửa trên slide. Chưa dựng PowerPoint theo brief.

Routes `/unit/6/lesson/2` với `picture-talk`, `toms-zoo-day`, `build-a-zoo`, `one-many-buzz`. Tiến trình dùng cơ chế đã mở hoạt động của shell. Trạng thái thử lại cho chọn sai, dừng audio khi chuyển cảnh/rời bài, hình tĩnh khi reduced motion. Kiểm tra thực tế và trạng thái triển khai được ghi riêng.

Validation: local Edge test passes all four normal activity routes, five viewport widths (320/390/768/1024/1366), five correct habitat placements, ten displayed animals, missing picture retry, one/many frame retry, native Higgs playback, word highlighting, native keyboard and reduced motion. No page errors or missing resources in the run. Manual checks confirmed map counts and the one/many wildlife photo grouping. Asset audit verified alpha, 16:9 scene dimensions and ten credited photographs. User browser open at the local speaking activity. Local preview only.

## Cập nhật khám phá
Bổ sung cửa bí mật vào One, Many & Buzz. Trẻ bấm mở, nhìn con vật xuất hiện, nghe câu hỏi rồi chọn khung câu và tự nói. Giữ mẫu Higgs và âm /z/. Kiểm tra local bốn route, năm cỡ màn hình, audio và bàn phím PASS. REA 7.1.0 cài riêng cùng Node 22.23.4, CLI --help chạy; chưa dùng REA phân tích website hay tạo motion asset mới.

## Zoo Trail và bộ GIF

REA 7.1.0 chạy trên Node 22.23.4 trong môi trường riêng. Phân tích đúng origin của demo Peekaboo Pals qua trình duyệt cô lập, sáu script quan sát và sáu script phân tích thành công. Evidence `ev_ea5ec99bee1a59fddee41663bf874742bbaa8343f11926593048ba307ff4dd79`. Các kết quả là phân tích tĩnh. Quan sát giao diện công khai xác nhận cách đưa hành động khám phá vào bên trong tranh. Thiết kế Zoo Trail dùng cảnh đồng cỏ nguyên bản, cổng hai cánh, tiến trình năm khu và hai lượt một/nhiều cho mỗi loài. Không sao chép script, ảnh hoặc âm thanh của trang tham khảo.

Hai GIF sáu khung không lặp nằm trong `assets/unit6/lesson2/motion/` cùng ảnh nguồn và manifest. Lá xuất hiện khi cổng mở xong. Ong bắt đầu vỗ cánh khi clip Higgs /z/ bắt đầu phát và chữ s sáng trong cùng nhịp. Chế độ giảm chuyển động hiện ảnh ong tĩnh và vẫn làm sáng chữ. Nguồn ảnh đồng cỏ nằm tại `source-art/trail-meadow.png`. Trang catalogue có mục Motion.

Kiểm tra bản local: bốn hoạt động qua năm độ rộng, đủ mười lượt Zoo Trail, hình GIF lá khi mở cổng và GIF ong khi phát /z/, chọn sai rồi thử lại, đủ số con trên bản đồ Build, audio và tô chữ thực, điều khiển bàn phím, giảm chuyển động. Không có lỗi trang hay tài nguyên thiếu trong lượt chạy. Bản trên trình duyệt đã mở thành công đến câu hỏi với một con hổ. Chưa triển khai công khai.

## One, Many & Buzz · Speaking check

- REA 7.1.0, public Easy Peasy English demos, parsed scripts per capture: Peekaboo Pals 6/6, Stress Bounce 2/2, Sneaky Spotlight 3/3, Little Classroom Quest 3/3. Public UI patterns used for comparison: reveal, sound-linked emphasis, look/choose/say. Academoo Track Builder 95/95. Counts apply to captured scripts only.
- Reference: https://github.com/h5p/h5p-speak-the-words for question and microphone interaction. Runtime: HTML, Web Animations, MediaRecorder and a worker with onnxruntime-web 1.22.0 (MIT). Local inference with https://huggingface.co/ron-jo/hubert-base-phoneme-en-onnx (Apache-2.0, pinned revision and SHA-256 in zoo-phones.js). First use fetches ~116 MB of model weights plus WASM. Audio stays in the browser. Mic requires localhost or HTTPS.
- Original microphone and stamp artwork in 08_Pronunciation. Reuse approved animals, GIF and Higgs audio. Model comparison highlights suffix near the CTC Z peak in each plural clip.
- AI mode gates next on the full frame, animal phones and ending. Teacher practice allows classroom use without a microphone. Z peak probability threshold .78 is a practice heuristic. No child calibration, no validated human pronunciation scores. Browser checks with 10 model clips, opposite targets and five synthetic truncations. Three truncations also affected the perceived stem. Recheck with classroom recordings before judging reliability.

## Child-facing Zoo Trail layout
The first view uses a full-width discovery gate. Revealing the animals pairs the picture with two sentence starters, then a single model sentence, listening controls and microphone. Narrow screens stack the photograph above the controls. The five habitat portraits show progress. Hear both and Teacher are expandable. The existing AI requirement applies in speaking mode. Browser screenshots and checks cover 320, 390, 768, 1024 and 1366 px.

### Safari art
ImageGen original trail-habitats.png (3 by 2 background sheet) and transparent trail-ranger.png in source-art. FFmpeg WebP exports in motion. Order tiger, bear, bird, hippo, crocodile, gate. The two door leaves pivot over the current habitat with Web Animations. Reuse the approved animal cutouts, Higgs models, bee and leaf GIFs. Reduced motion reveals the habitat directly.

Zoo Trail warms the speech worker on activity entry when recording is available and Save-Data is off. Speak requests the mic immediately. Only grading waits for initialization. Leaving the game cancels warm-up. The model is still fetched once per available browser cache.

Build a Zoo opens a centered mission ticket for each area. Original ImageGen mission-board.webp frames the exact count of approved cutouts and highlights the plural s. Let’s go closes the dialog and View ticket reopens it. Tested all five groups, with screenshots of three birds at 1280 and 390 px.
