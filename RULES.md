# Quy tắc phát triển web Family and Friends – Letter Land

## Shared answer emote GIF and sound standard - 2026-12-08

The user explicitly requests animated correct/retry emotes with accompanying sound for all existing games and future games. Use the original shared set in assets/shared-emotes through LearningEmotes / LearningFeedback. This extends feedback in the existing games; it does not authorize rewriting their mechanics, grading, content or progress.

- Every actual checked correct/wrong answer must signal its semantic result, including canvas games. Prefer LearningFeedback.play('correct'/'retry', target) when that game already uses the shared lane, or dispatch learning:answer-feedback with kind correct/retry at the authoritative result. Existing legacy correctFx/retryFx, class/SFX/foley adapters are retained for older games. Never infer correctness from generic notification text, a selected tile, a heard model, score appearance or an HTTP success.
- The short original GIF plays once near a free corner, never over the answer/character or as a blocking modal. Correct is warm celebration; retry is curious/encouraging, never angry, crying or humiliating. Do not add unlocks, extra buttons, long celebrations, repetitive flashes or arbitrary confetti. Preserve game-specific character GIFs and the number/Higgs bounce already approved.
- Keep native pose sheets, registered frames, alpha stills, GIF timing/contact markers, audio sources and hashes. SFX is short and soft; do not layer duplicate sounds or talk over Higgs/microphone. Use existing compatible game SFX when already paired, otherwise the original contact chime. New spoken feedback, if needed, must use the approved Higgs reference.
- UNCLEAR, silence, failed microphone/network and provider errors are neutral technical states, never a wrong-answer emote or a success. Emotes consume existing validated results; they must never change an evaluator, grant stars or advance a round.
- Stop pending/current emotes and sound on leave, new game, hidden, restart, mute and capture; native fullscreen placement must work. Reduced motion uses the registered still with the same semantic result. Test real native correct/retry paths across old/new game families, touch and audio interruption; report source coverage separately from individual gameplay verification.


## Đồng bộ giọng tên chữ và âm chữ — nhắc lại 2026-12-03

- Mọi voice, bao gồm tên chữ và phoneme, phải dùng Higgs TTS với đúng reference đã duyệt của bộ bài. Không ghép clip IPA/người đọc bên ngoài vào giữa các clip Higgs, dù nguồn tham chiếu phát âm có uy tín. Nguồn ngoài chỉ dùng nghiên cứu, không được tự thay thành voice trong game.
- Tên chữ và âm chữ là hai nội dung riêng nhưng phải đồng bộ người đọc, pitch gốc và mức âm lượng. Nếu Higgs chưa tạo được âm phù hợp, báo đúng phần còn thiếu; không tự thay người đọc. ASR hoặc chữ nhập “Mmm” không tự chứng minh phoneme đã chuẩn; giữ provenance và tình trạng kiểm tra thật.

## Bộ repo thiết kế và asset riêng từng game — yêu cầu2026-12-01

- Đọc `docs/GAME_DESIGN_TOOLKIT.md` khi thiết kế/nâng cấp game. Giữ toàn bộ repo đã trao đổi làm thư viện công cụ dùng lâu dài; mỗi kế hoạch ghi repo nào dùng runtime, authoring có file thật, tham khảo hoặc không cần. Không nói đã tích hợp/cài/chạy công cụ nếu chỉ đọc tài liệu hoặc tạo handoff tương thích.
- Mỗi game có bộ bối cảnh, vật tương tác, UI theo thao tác, ảnh bìa và feedback motion riêng để nhìn vào phân biệt được. Chỉ đổi màu hoặc bìa trong một màn chơi chung chưa đáp ứng yêu cầu. Nhân vật, font và giọng đã duyệt có thể được dùng chung rõ ràng.
- Bàn giao kèm trang xem asset/GIF/audio theo từng game và đường dẫn chơi; không chỉ đưa manifest hoặc banner. Kiểm tra cảnh và chuyển động thật, điểm chạm/âm thanh, giữ native source và nguồn/license. Game đã chốt stack không hỏi lại chỉ vì mở rộng asset.

## Hỗ trợ học lần đầu — Unit 5 Lesson 1, yêu cầu 2026-11-27

- Mặc định Learn together, theo cặp từ nhỏ. Present chỉ ghi đã nghe/khám phá; không gọi đó là đã nhớ hoặc thành thạo. Practice là lựa chọn rõ ràng, không ép trẻ mới học vào bài đọc/nói độc lập.
- Camera, Helping và Workshop có lượt xem–nghe mẫu, sau đó hai lựa chọn trong cặp đang học. Lượt vừa xem mẫu, xin trợ giúp hoặc chọn sai đều ghi có hỗ trợ. Chỉ lượt tự chọn đúng, có lượt khác xen giữa, mới tính vào điều kiện chuyển cặp. Hai lượt mỗi từ là quy tắc tiến trình của phiên này, không phải ngưỡng đã được kiểm chứng về trí nhớ.
- Chọn sai trong Learn together phải được dạy lại bằng liên kết hình–từ–câu, chờ audio kết thúc rồi thử có hỗ trợ. Không tự sửa thành đúng, không phát thưởng/ghi nhận ảnh chỉ vì đã nghe mẫu. Giữ Camera không lộ đáp án ở lượt nghe độc lập; chỉ hiện từ/đánh dấu mục tiêu trong phần minh họa có trợ giúp rõ ràng.
- Không trừ sao do thử sai trong Learn together; vẫn phải hoàn thành nhiệm vụ thực tế mới được ghi hoàn tất. Có thể ôn tiếp cặp đã đủ điều kiện hoặc Finish for now; nghỉ giữa chừng không phát completion/sao và không gắn nhãn thất bại.
- Reporter Learn together cho nghe và luyện cùng giáo viên, không bắt AI duyệt mới sang hình tiếp theo. Nghe mẫu không được ghi thành câu AI đã nhận đúng; nếu có hình chỉ nghe thì không trao completion key dành cho đủ sáu câu được nhận diện. Practice giữ evaluator và gate nói thật.
- Không suy luận năng lực từ lỗi mic/ASR/mạng, không lưu bản ghi/transcript hoặc hồ sơ nhãn “chậm nhớ”. Điều kiện luyện trong phiên và kết quả chơi không chứng minh hiệu quả học tập; cần quan sát trẻ thực tế. Giữ progress tốt nhất và dữ liệu người học đang có.


## Font giao diện và phản hồi đúng — yêu cầu 2026-11-27

- Bộ font giao diện hiện hành: Nunito cho menu, nút, hướng dẫn và trạng thái; Baloo 2 cho tiêu đề/tên game. Dùng file local và lưu nguồn/giấy phép/hash. Không ép lại Fredoka hoặc Outfit cho toàn bộ UI riêng lẻ. Mẫu đồ chữ, glyph và chữ học đã duyệt có vai trò riêng, giữ hình dạng chuẩn.
- Phản hồi đúng cần có thiết kế VFX/SFX riêng theo nhịp: chạm đúng, xác nhận gọn tại lựa chọn, rồi ghi nhận vào mục tiêu/bộ sưu tập. Tạo asset motion/GIF phù hợp khi cần; không chỉ vẽ một vòng tròn/dấu tick phẳng hoặc rải hạt tùy ý rồi coi là xong.
- Ưu tiên cảm giác hoàn thiện, ánh sáng có tiết chế, điểm neo đúng và âm thanh ngắn, mềm. Không che mặt nhân vật/từ đang học, không chớp liên tục hoặc phá nhịp học. Tiếng xác nhận kết thúc trước giọng Higgs; dùng sự kiện audio thật. Mute, hidden, recording, leave/restart và reduced motion có đường xử lý đầy đủ.
- Thử lại và AI chưa nhận diện chắc chắn phải khác đúng. Không tặng hiệu ứng đạt cho UNCLEAR/lỗi mạng; không dùng phần thưởng để thay đổi các gate nghe/nói/chấm đã duyệt. Lưu nhịp VFX/SFX, nguồn âm thanh, sprite frames, anchor, duration và bằng chứng chạy thật trong plan MD của game.

## Chuẩn asset motion dạng GIF — 2026-11-17

- Khi tạo motion mới cho game, tạo asset GIF riêng theo mẫu Lion đánh trống hai tay đã duyệt trong Beat Band. Dùng các tư thế hoàn chỉnh để tay, thân, dụng cụ và vật bị tác động ăn khớp tại điểm chạm. Tham chiếu `assets/beat-band/lion-drum-v3.gif`.
- Ghép ảnh tĩnh chờ và GIF trên cùng kích thước khung, cùng điểm neo. Xuất nền trong suốt cho sprite cần ráp vào cảnh. GIF phát theo hành động của trẻ, có thể phát lại từ đầu và trở về tư thế chờ.
- Ghi mốc các khung va chạm và đồng bộ file âm thanh riêng theo từng mốc. Kiểm tra ở tốc độ chơi thực tế, gồm điểm tiếp xúc, độ khớp tiếng, phát lại và chế độ giảm chuyển động.


## Bộ asset chữ cho bài letter mới — yêu cầu 2026-11-12

- Tạo bộ chữ riêng như H/I/J: chữ hoa và chữ thường tách nền, bảng cặp chữ, thẻ từ minh họa và trạng thái sáng phù hợp. Không chỉ dùng font gõ lên vật thể rồi coi đó là bộ asset chữ.
- Gắn hình chữ vào các vị trí học chữ trong game; giữ nhãn truy cập và chữ từ/câu thật để đọc rõ. Asset chữ trang trí không thay khuôn/nét viết chuẩn của bài đồ E/F.
- Giữ hình từ vựng và Higgs đã được duyệt khi phù hợp. Tên chữ và âm chữ là hai loại riêng; không dùng clip tên chữ thay cho phoneme chưa được kiểm tra.
- Không tự tạo lại các bộ H/I/J đã duyệt khi làm bộ mới; lưu source, manifest và kiểm tra chữ hoa–thường, alpha, cách gắn, voice/glow và kích thước hiển thị.

## Tiêu chuẩn bài đồ chữ — mẫu E/F fish/farm, đính chính cuối 2026-10-28

Yêu cầu mới nhất của người dùng: tự đối chiếu và làm giống bài E/F, fish, farm đã có. Mẫu chuẩn là Trace & Hatch / Trace & Swim (games.eetrace/fftrace), không tiếp tục diễn giải thành bài quét tô diện tích riêng.

- Dùng lại traceCardHTML và bindTraceCard: cả từ xuất hiện, mỗi chữ nằm trong ô riêng, có ô đang làm rõ ràng; chữ hoàn thành giữ lại.
- Khuôn nét liền nhạt; nét màu lấp đầy đúng bề ngang khuôn khi trẻ kéo theo mẫu. Guide và ink phải cùng độ rộng (18 đơn vị như mẫu hiện tại), không đầu bút nhỏ nằm giữa nét lớn.
- Theo cùng phản hồi bắt đầu/tiến độ/nhấc tay/hoàn thành, tự chuyển ô sau khi xong chữ, Next word khi xong từ. Giữ dạng chữ/nét/chấm của mẫu gốc, không thay bằng bảng chữ khổng lồ đơn lẻ hay thêm lượt bấm Next letter.
- Những chữ chưa có trong E/F dùng hình học đã duyệt nhưng cùng renderer và binder; viewBox/input phải khớp. Kiểm tra đủ từ bằng chuột/cảm ứng và năm độ rộng.
- Giữ Higgs, ảnh gia đình, route và progress. Tự viết có vùng riêng, không tự chấm khả năng viết.
- Nếu người dùng nói giống một bài cũ, mở/kiểm tra thực tế bài đó trước, dùng lại cơ chế đã có; không chỉ suy đoán từ câu mô tả. Tiêu chuẩn này thay thế các diễn giải đồ/tô đã ghi trước đó; không tự sửa game ngoài phạm vi.

Ngày tạo: 2026-10-07. Áp dụng cho giao diện, trò chơi, audio, Speaking AI và hệ thống tiến trình của dự án này.

## 1. Cách áp dụng

- Đọc file này trước khi sửa dự án. Chỉ thực hiện phạm vi người dùng yêu cầu; giữ nguyên các phần đã được duyệt.
- Yêu cầu mới, rõ ràng của người dùng được ưu tiên hơn quy tắc trong file này. Nếu có mâu thuẫn thực sự, nêu phần bị ảnh hưởng trước khi thực hiện.
- Đây là tài liệu quy tắc dự án, không phải cơ chế tự động nạp cấu hình của Codex. Khi giao việc cho công cụ AI khác, yêu cầu công cụ đọc `RULES.md`.
- Không tự thay framework, viết lại toàn bộ game, đổi nhà cung cấp giọng đọc hoặc đổi chương trình học chỉ để thuận tiện triển khai.

## 2. Mục tiêu sản phẩm

- Tạo trải nghiệm như một app học tập cho trẻ mầm non: hình ảnh lớn, nhiệm vụ rõ, phản hồi ấm áp và ít chữ.
- Ưu tiên việc trẻ hiểu câu hỏi, nhớ từ và dùng được câu hoàn chỉnh. Hiệu ứng và điểm thưởng phải hỗ trợ mục tiêu học.
- Không khẳng định chơi game hoặc được AI duyệt đồng nghĩa trẻ đã thành thạo. Phân biệt luyện tập có hỗ trợ với thực hiện độc lập.
- Nội dung hiển thị cho trẻ dùng tiếng Anh. Tài liệu kỹ thuật và hướng dẫn giáo viên có thể dùng tiếng Việt.

## 3. Giao diện và điều hướng

- Chuẩn thẻ danh mục mới nhất (2026-10-29): lấy trang sáu Lesson của Unit 3 làm mẫu cho các Unit khác và các thiết kế sau này. Dùng viền liền, nền sáng, bo góc và bóng nhẹ thống nhất; không bao thẻ Unit/Lesson/Activity hoặc khung trang bằng viền nét đứt. Bài chưa có hoạt động vẫn dùng cùng kiểu thẻ, ghi “Coming soon” và giữ trạng thái chưa mở; không tạo tiến trình giả. Căn đầu ảnh và nội dung thẻ nhất quán. Quy định này áp dụng cho danh mục/giao diện; không tự sửa vùng thả hoặc mẫu đồ chữ trong game đã duyệt.

- Giữ hệ thống sidebar, Letter Land, các game, hình ảnh và phong cách đã được duyệt khi thay đổi một phần giao diện.
- Luồng học chính: chọn Unit → chọn một trong sáu Lesson → chọn hoạt động → chơi → xem kết quả và tiếp tục.
- Dùng trang Unit 3 Lesson 1 làm nền tảng bố cục Lesson tái sử dụng; thay dữ liệu nội dung thay vì sao chép nhiều giao diện riêng.
- Một màn hình có một hành động chính dễ nhận ra. Nút quay lại, nghe lại và tiếp tục phải nhất quán giữa các game.
- Asset thẻ Lesson/Unit phải là phần chính của thẻ có thể bấm, đủ lớn để đọc; không đặt như thumbnail nhỏ bên cạnh một khung trống.
- Tránh banner lớn chỉ chứa chữ, khoảng trắng quá dài, các bảng số liệu kiểu quản trị và nhiều nút trùng chức năng.
- Chữ dùng font tròn, rõ, hỗ trợ ký tự cần thiết và có giấy phép phù hợp. Giữ một hệ thống font nhất quán; không thay riêng từng game tùy ý.
- Hướng dẫn và câu học phải đọc rõ trên màn hình chơi. Không thu nhỏ chữ để ép nội dung vào khung.
- Vùng bấm chính tối thiểu 48 × 48 CSS px. Chức năng quan trọng không được phụ thuộc vào hover.
- Kiểm tra ở chiều rộng 320, 390, 768, 1024 và 1366 px: không tràn ngang, che nút, cắt câu hoặc chồng hình.
- Hỗ trợ bàn phím, trạng thái focus, nhãn nút phù hợp và `prefers-reduced-motion`. Không chỉ dùng màu để báo đúng/sai.

## 4. Nội dung và phân Lesson

Unit 2 giữ đúng thứ tự người dùng đã cung cấp:

| Lesson | Nội dung |
| --- | --- |
| 1 | Words – School things |
| 2 | Grammar – What's this? / It's a… |
| 3 | Sounds and letters – Ee, egg, elephant |
| 4 | Numbers – 5: five, 6: six |
| 5 | Letter Ff – fish, farm |
| 6 | Story |

- Không gom lại Unit 2 thành một thư viện trộn mọi nội dung.
- Ellie’s Classroom Adventure là hoạt động mở rộng trong cấu trúc hiện tại; không tự gán lại vào Lesson theo sách.
- Không tự sáng tác nội dung sách cho Lesson chưa có tài liệu. Hiển thị trạng thái chưa có nội dung một cách rõ ràng.
- Unit 3 dùng dữ liệu và hoạt động hiện có; không suy ra thứ tự bài từ một asset minh họa.
- Ngữ pháp phải đúng: `It's a pencil.`, `It's an egg.`, `Is it a robot?`, `Yes, it is.`, `No, it isn't.`
- Không dùng phiên âm tiếng Việt hoặc IPA trong giao diện trẻ nếu chưa được yêu cầu.

## 5. Asset và tài nguyên

- Ưu tiên asset người dùng cung cấp và hình sách đã được cho phép sử dụng. Không thay bằng ảnh AI ngẫu nhiên.
- Giữ tỷ lệ hình, nền trong suốt, viền và chất lượng của bộ asset. Kiểm tra hình thực tế khi đưa vào giao diện.
- Với sprite sheet, tách hoặc định vị từng phần chính xác; không đưa cả sheet lên một nút hay kéo méo ảnh.
- Asset mới cần phù hợp với bộ hiện có về màu, độ bóng, viền, tỷ lệ và độ thân thiện.
- Tài nguyên từ bên ngoài phải có nguồn và điều kiện sử dụng rõ ràng; lưu ghi chú giấy phép cùng bộ tài nguyên.
- Không xóa asset đang dùng hoặc thay đường dẫn âm thầm. Kiểm tra nơi tham chiếu trước khi sửa.

## 6. Audio và Build a Sentence

- Unit 2 dùng bộ Higgs TTS đã tích hợp. Unit 3 giữ các clip Higgs đã được duyệt. Không tự chuyển sang Qwen, giọng trình duyệt hoặc dịch vụ khác.
- Giọng phải nhất quán, rõ, tự nhiên và phù hợp với trẻ; phân biệt tên chữ, âm chữ, từ và câu.
- Khi trẻ cầm/chọn một thẻ từ trong Build a Sentence, chỉ đọc từ trên thẻ đó. Dùng danh sách token xác định bằng code/dữ liệu, không gọi AI để tách câu mỗi lượt.
- Giữ `What's` và `It's` là token nguyên vẹn; dấu câu không được tạo thành một âm đọc riêng.
- Khi ghép đúng và đủ câu, đọc cả câu. Không đọc câu thành công khi thiếu từ hoặc sai thứ tự.
- Chờ sự kiện kết thúc audio trước khi chuyển lượt; không dùng thời gian chờ cố định để đoán độ dài clip.
- Không phát chồng lời hướng dẫn, từ, câu và feedback. Hủy lượt audio cũ khi người dùng rời hoạt động.
- `AbortError` do hủy/chuyển lượt không phải bằng chứng file hỏng; không đổi giọng fallback vì lỗi hủy này.
- Không phát lời mẫu hoặc SFX trong khi đang thu âm trẻ. Tuân thủ trạng thái bật/tắt âm thanh của app.
- Báo rõ file thiếu hoặc lỗi phát. Không dùng lời gọi hàm thành công để thay cho kiểm tra audio thực tế.

## 7. Speaking AI và công bằng với trẻ

- Dùng ranh giới thu âm chung trong `unit3-speech.js`, cấu hình trong `data/speech-config.js` và Worker trong `cloudflare/toy-buddy-speech/`.
- Hiện tại cho ghi tối đa 8 giây, có nút Done. Nếu đổi thời lượng, cập nhật đồng bộ UI, adapter và kiểm thử.
- Phân biệt: ghi âm → đang nhận diện → câu đầy đủ đúng → câu chưa đủ → nội dung sai → AI chưa nhận diện chắc chắn.
- `UNCLEAR`, lỗi mạng hoặc lỗi nhận diện không được tính là lỗi phát âm của trẻ, không trừ điểm hoặc tăng số lần trả lời sai.
- Không kết luận trẻ nói sai chỉ vì người lớn được nhận diện còn trẻ không được nhận diện.
- Chỉ bỏ từ đệm và từ lặp liền nhau theo quy tắc đã kiểm thử. Không tự thêm từ thiếu, đoán đồ vật hoặc sửa ý nghĩa để cho qua.
- Một từ như `robot`, hoặc chỉ `yes`/`no`, chưa đáp ứng nhiệm vụ yêu cầu câu đầy đủ.
- Đối chiếu cả cấu trúc, a/an, đúng đồ vật và ý nghĩa yes/no. Không cho câu trái nghĩa đạt điểm.
- Context nhận diện chỉ cung cấp vốn từ của bài học; không cung cấp sẵn câu đúng hay gợi ý chỉ có đáp án mục tiêu.
- Giáo viên có thể nghe lại, xem transcript/lý do và xác nhận câu đầy đủ. Ghi `teacher-confirmed` riêng; không tính thành AI tự nhận đúng hoặc thành tích độc lập.
- Chế độ trẻ hỏi AI phải có tín hiệu rõ “Your turn to ask”; khác trực quan với chế độ trẻ trả lời AI.
- Với Mystery Toy, giữ đồ vật ẩn tới khi đoán đúng. Chỉ trao thưởng khi câu hỏi đầy đủ và AI trả lời Yes cho đồ vật thực tế; số lần đoán hợp lệ ảnh hưởng số sao. Lỗi nhận diện không tính là một lần đoán sai.
- Whisper là nhận diện lời nói, không phải điểm đánh giá phát âm. Không hiển thị hoặc tuyên bố điểm phát âm khi chưa có hệ thống đánh giá tương ứng.
- Không tuyên bố độ chính xác với trẻ từ test mock hoặc giọng người lớn. Đánh giá thực tế cần bản ghi được cho phép và đối chiếu nhận xét giáo viên.

## 8. Tiến trình, sao và phản hồi

- Dùng hệ thống chung trong `app/progress.js`; mọi game có tính sao phải có khóa hoạt động ổn định và cập nhật qua API chung.
- Hiển thị tiến trình và sao ngay trong màn hình chơi, đồng thời giữ tổng hợp ở bản đồ học tập.
- Chơi lại không được cộng trùng thành tích cùng một kết quả. Giữ quy tắc điểm tốt nhất và tách dữ liệu từng người học.
- Phân biệt số sao, số hoạt động hoàn thành, AI xác nhận và giáo viên hỗ trợ. Không dùng một con số thay cho mọi loại năng lực.
- Hoạt động mới phải đăng ký với hệ thống tiến trình; không tự lưu thêm một bộ điểm riêng.
- Phản hồi đúng cần rõ, vui và ngắn; phản hồi chưa đúng phải khuyến khích thử lại, không làm trẻ xấu hổ.
- VFX/SFX dùng qua cơ chế chung để nhiều game cùng hưởng. Có phản hồi bấm, đặt thẻ, đúng, thử lại, nhận sao và hoàn thành.
- SFX không lấn lời đọc; không phát lặp dồn khi bấm nhanh. VFX không che câu học/nút và không nhấp nháy mạnh.
- Hiệu ứng phải được dọn khi rời màn hình và giảm chuyển động theo tùy chọn hệ thống.

## 9. Dữ liệu, bảo mật và vòng đời

- Token, khóa API và thông tin bí mật không được đặt trong frontend, commit hoặc log. Frontend chỉ chứa endpoint công khai.
- Giữ kiểm tra origin, giới hạn kích thước upload, rate limit, timeout và kiểm tra payload tại Worker.
- Audio nghe lại của trẻ là Blob tạm trong tab; thu hồi URL khi thay clip, đổi lượt hoặc rời hoạt động. Không tự lưu transcript/recording lâu dài.
- Dừng thu âm khi rời hoạt động hoặc chuyển app sang nền; kết quả cũ không được sửa trạng thái vòng chơi mới.
- Không gửi bản ghi hoặc dữ liệu học sinh sang nhà cung cấp mới khi chưa có yêu cầu phù hợp.

## 10. Cấu trúc và sửa code

- Giữ kiến trúc JavaScript hiện có. Điều hướng nằm trong `app/`, tiện ích dùng chung trong `shared/`, cấu hình/nội dung trong `data/`, tài nguyên trong `assets/`.
- Ưu tiên sửa thành phần chung khi vấn đề ảnh hưởng nhiều game; tránh vá một game rồi tuyên bố áp dụng toàn bộ.
- Không sửa các engine inline trong `index.html` ngoài phạm vi cần thiết. Đọc adapter và nơi gọi trước khi thay logic.
- Giữ route, ID hoạt động và khóa tiến trình đang dùng để dữ liệu học cũ còn truy cập được.
- Thay đổi cần dễ review, có xử lý lỗi và dọn event/timer/audio; tránh thêm thư viện lớn cho một hiệu ứng nhỏ.

## 11. Kiểm tra và bàn giao

- Chạy kiểm tra liên quan tới phần thay đổi; không chỉ kiểm tra cú pháp hoặc nhìn source.
- Điều hướng: `tests/navigation.spec.cjs`. Giao diện: các test layout/app hiện có và kiểm tra trực quan ở các kích thước cần thiết.
- Audio: `tests/unit2-higgs-voice.spec.cjs`, `tests/sentence-word-audio.spec.cjs` và kiểm tra file thực tế.
- Speaking: `tests/child-speech-evaluator.spec.cjs`, `tests/speech-adapter.spec.cjs`, `tests/child-speaking.spec.cjs`, `tests/toy-speech-worker.spec.mjs` và test Unit 3 liên quan.
- Tiến trình/hiệu ứng: `tests/learning-rewards.spec.cjs` và các test feedback/click-sound liên quan.
- Test nhận diện mock chứng minh luồng UI và logic; test live chứng minh endpoint xử lý mẫu đó. Hai loại này không tự chứng minh chất lượng nhận diện trẻ.
- Kiểm tra cả trường hợp sai, thiếu câu, im lặng, mạng lỗi, từ chối mic, bấm nhanh, chơi lại và rời màn hình nếu thay đổi có liên quan.
- Khi triển khai đã được yêu cầu, kiểm tra repo/nhánh thực tế, đồng bộ đúng file, cache-bust file thay đổi và xác nhận bản GitHub Pages/Worker được phục vụ.
- Không tuyên bố “đã lên web” chỉ vì có commit hoặc bản local chạy. Không publish thay đổi ngoài phạm vi được yêu cầu.
- Báo cáo bằng tiếng Việt: đã đổi gì, ở đâu, đã kiểm tra gì, link/file mở được và giới hạn còn lại. Không khẳng định kết quả chưa có bằng chứng.

## 12. Những việc không được làm

- Không đổi asset, audio, font hoặc bố cục đã duyệt ngoài phạm vi yêu cầu.
- Không cho qua câu thiếu/sai chỉ để tăng tỷ lệ thành công của AI.
- Không trừ điểm trẻ do lỗi nhận diện, lỗi mạng hoặc lỗi thiết bị.
- Không dùng thời gian chờ cố định thay cho kết thúc audio.
- Không để hiệu ứng/âm thanh trang trí gây cản trở học hoặc thu âm.
- Không nhầm xác nhận của giáo viên với thành tích độc lập.
- Không xóa dữ liệu người học, tài nguyên hay bản phát hành cũ khi chưa được yêu cầu.


## 13. Quy trình bắt buộc cho mỗi game mới hoặc nâng cấp lớn

Yêu cầu người dùng ngày 2026-10-14: dựa vào repo/thư viện animation chuyên sâu, có rules/plan riêng, xác định skills và bám theo plan để người dùng không phải nhắc lại.

- Trước khi đề xuất game, đọc tài liệu này và docs/GAME_WORKFLOW.md; xác định Lesson, mục tiêu học, hoạt động hiện có, route và khóa tiến trình cần giữ.
- Mỗi đề xuất game mới phải đưa ra 2–3 phương án repo/stack thực sự phù hợp, có phương án được khuyến nghị. Nêu rõ vai trò, ví dụ/tài liệu tham khảo, giấy phép và đánh đổi. Hỏi người dùng chọn hướng bằng một câu hỏi gọn, cho phép người dùng giao lại việc chọn. Không đưa một danh sách thư viện để người dùng tự nghiên cứu.
- Ghi lựa chọn vào docs/game-plans/<game>/PLAN.md cùng danh sách skills và vai trò của từng skill. Khi người dùng đã chọn, tiếp tục theo lựa chọn đó; không hỏi lại khi chỉ tiếp tục cùng game.
- Tạo RULES.md và PLAN.md riêng cho game bằng mẫu trong docs/game-plans/TEMPLATE/. RULES riêng bổ sung ràng buộc cụ thể, không sao chép toàn bộ rules gốc.
- Dùng repo/thư viện trưởng thành cho animation/rendering khi phù hợp. Kiểm tra source/tài liệu chính thức, phiên bản tương thích, giấy phép và vòng đời. Không tự viết lại animation engine/particle engine/renderer khi stack đã chọn cung cấp khả năng đó. Choreography, luật chơi và tích hợp app vẫn phải được thiết kế cho bài học cụ thể.
- Không coi việc thêm GSAP/PixiJS hoặc cài skill là bằng chứng game đã hấp dẫn. Chất lượng được xét trên cảnh thực tế, thao tác trẻ, nhịp animation, tính rõ ràng và video trước/sau.
- Asset phải có art direction và kế hoạch tách lớp trước khi tạo. Ưu tiên nét mềm, giảm độ bóng nhựa khi người dùng đã yêu cầu. Chuyển động cánh/lá/ong cần lớp riêng; không kéo giãn cả tấm hình thay cho chuyển động bộ phận.
- Skills mặc định cần cân nhắc: frontend-design (giao diện), interaction-design (trạng thái/nhịp), imagegen (raster asset), design-critique (tự đánh giá). Dùng engineering:debug/testing-strategy/deploy-checklist khi phạm vi phù hợp; ghi rõ skill nào đã đọc và dùng, skill nào mới dự kiến. Tham khảo gsap-skills chính thức khi xây timeline; không tuyên bố skill bên ngoài đã cài nếu chưa cài.
- Kế hoạch phải có trạng thái và bằng chứng cho: nội dung/audio, asset, scene/UI, animation/VFX/SFX, kiểm tra, self-review, triển khai. Cập nhật khi đổi scope hoặc phát hiện giới hạn.
- Trước bàn giao, kiểm tra video chuyển động thực tế, ảnh ở năm độ rộng đã quy định, audio-ended gating, lỗi, mute, reduced motion, dừng khi rời game, tiến trình/sao và bản công khai. Không khẳng định độ mượt/performance nếu chưa đo; không khẳng định trẻ học tốt hơn từ kiểm tra kỹ thuật.
- Khi báo cáo, nêu game nào đã được nâng cấp, repo/skills đã dùng, điều đã kiểm chứng và phần còn lại. Không tuyên bố áp dụng toàn bộ app khi chỉ đổi một hoạt động.

## 14. Speaking tự đánh giá — cập nhật 2026-10-14

Theo yêu cầu mới: speaking trên web dùng Cloudflare tự nhận diện/phản hồi; không đặt Teacher Check hoặc nút duyệt thủ công trong luồng trẻ. Bản ghi tạm vẫn nghe lại được. UNCLEAR/lỗi mic/mạng dẫn tới retry AI, không tính sai. Linh hoạt với biến thể ASR có ranh giới và lượt nhận diện trung lập; vẫn giữ đủ cấu trúc, polarity và đúng đồ vật. Không gọi đây là điểm phát âm, không dùng Whisper chấm âm đơn. Tham khảo docs/CHILD_SPEECH_AUTO.md; quy định này thay phần manual confirmation trong mục 7 cho luồng chơi hiện tại.

## 15. Bắt buộc cho mọi game: asset, font và Higgs TTS — 2026-10-27

- Mỗi game mới hoặc nâng cấp lớn phải tạo và gắn bộ asset tương ứng với chính cách chơi: background, nhân vật/vật thể tương tác, bộ phận chuyển động, thẻ/khung/nút chính và trạng thái đúng/thử lại/thưởng theo nhu cầu của game. Liệt kê từng asset cần có và đánh dấu N/A kèm lý do cho thành phần không dùng. Không coi banner Lesson/Unit, tranh nền chung hoặc nút CSS tạm là bộ asset tương tác đã hoàn thành.
- Giữ nhân vật/hình từ vựng sách đã được duyệt. Tạo các asset hỗ trợ và lớp chuyển động phù hợp phong cách Unit 2–3; nguồn crop/tách lớp phải ghi rõ. Mỗi asset bắt buộc có file trong repo, nguồn/prompt, vị trí sử dụng và kiểm tra trực quan sau khi gắn.
- Font mặc định bắt buộc là hệ thống `var(--app-font)` trong `shared/app-typography.css`: **App Outfit** local (Outfit Bold 700 / ExtraBold 800). Chữ DOM và chữ PixiJS/Phaser phải thống nhất; canvas chờ font tải. Mức chuẩn: nội dung 18px, nút 20px, tiêu đề clamp(30px,3vw,42px); từ mục tiêu 24–40px tuỳ bố cục. Trên mobile giữ chữ chính dễ đọc và vùng chạm tối thiểu 48px. Bảng chữ/trace dùng mẫu chữ được duyệt khi cần đúng dạng viết, ghi ngoại lệ trong plan. Tiêu đề raster dùng kiểu chữ của bộ banner đã duyệt, nội dung nhiệm vụ động vẫn là chữ thật.
- Mọi voice mới (từ, tên chữ, âm, câu hỏi, hướng dẫn, phản hồi, chant) **bắt buộc tạo bằng Higgs TTS** và bám giọng/reference đã được duyệt cho bộ bài. Dùng lại clip Higgs đã duyệt nếu đúng nội dung và giọng. Không dùng browser TTS, giọng hệ điều hành, nhà cung cấp khác hoặc giọng placeholder thay thế. Âm nhạc/SFX là hạng mục riêng, không phải voice.
- Plan phải có bảng kiểm asset–font–voice, manifest audio (engine, voice/reference, script, file, tình trạng nghe kiểm tra), bằng chứng render và motion. Chỉ đánh dấu hoàn thành khi asset đã gắn, font đã xác nhận và clip Higgs chạy thực tế. Nếu tạo Higgs/asset bị chặn, báo chính xác phần thiếu, không âm thầm thay nguồn.

## Đồng bộ câu với voice — yêu cầu 2026-11-05
- Với câu học mới hoặc phần câu được sửa từ nay: khi Higgs TTS đọc đến từ nào, từ đó phải có hiệu ứng sáng rõ tại đúng vị trí trong câu. Dùng mốc từng từ bám clip thực tế và Audio.currentTime; không chia đều tổng thời lượng hay dùng bộ đếm chạy độc lập.
- Lưu mốc theo clip/version/hash; khi đổi audio cần căn lại. Dừng/tắt sáng khi pause, mute, kết thúc, lỗi hoặc rời hoạt động; reduced motion giữ sáng tĩnh. Không chớp liên tục hay che chữ.
- Giữ giọng Higgs đã duyệt; ghi rõ phạm vi game đã tích hợp, không tuyên bố mọi game cũ đã có khi chưa kiểm tra.

- Phạm vi đính chính của người dùng: áp dụng đồng bộ voice cho TOÀN BỘ hoạt động Unit 4 đang có (Lesson 1–3), không chỉ Sentence Puzzle. Dùng dịch vụ Unit4ReadAlong theo catalogue audio đã căn mốc. Màn DOM sáng từ tại chỗ khi có câu tương ứng; màn canvas có dải lời đọc đồng bộ. Không đồng bộ SFX/nhạc hoặc bản ghi của trẻ. Lesson chưa có game không tính đã triển khai.
