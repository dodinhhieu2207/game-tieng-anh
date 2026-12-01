# Bộ công cụ thiết kế game dùng lâu dài

Yêu cầu người dùng2026-12-01: giữ toàn bộ repo đã tham khảo làm thư viện thiết kế cho các game sau; mỗi game có bộ asset riêng nhìn vào phân biệt được. Đây là chuẩn làm việc trong dự án, không phải tuyên bố đã cài/chạy toàn bộ công cụ.

## Áp dụng trong mọi kế hoạch

1. Đọc RULES.md, GAME_WORKFLOW.md và toolkit này. Chốt mục tiêu học, tương tác, hình thức phản hồi trước khi chọn engine. Game đã có stack được duyệt thì tiếp tục stack đó.
2. Tạo bảng vai trò công cụ: **runtime đã chạy**, **công cụ authoring đã xuất file thật**, **tham khảo thiết kế**, hoặc **không cần cho nhiệm vụ này**. Không đổi “tham khảo” thành “đã tích hợp”.
3. Mỗi game có nhận diện riêng: bối cảnh, vật tương tác, bề mặt UI theo thao tác, ảnh bìa và feedback motion. Đổi màu/ảnh bìa trên cùng màn chơi chưa đủ. Nhân vật, font và giọng đã duyệt có thể chung để trẻ nhận diện ổn định; phải ghi rõ phần dùng chung.
4. Asset motion cần tư thế thật, điểm neo, các bộ phận nối đúng và khung chạm/tiếng tương ứng. GIF phát lại từ đầu, có still cùng khung; cue bị hủy khi rời/mute/ghi âm. Repo animation không thay việc tạo artwork hoặc thử chuyển động thật.
5. Có trang xem asset từng game: cảnh/UI/đạo cụ, nút phát GIF, audio, đường dẫn chơi và nguồn. Xem scene/video chạy thật trước khi mở rộng; kiểm tra đủ trạng thái đúng/thử lại/lỗi/giảm chuyển động.

## Thư viện repo và vai trò

| Repo chính thức | Vai trò trong quy trình | Tình trạng và điều kiện dùng |
|---|---|---|
| [Penpot](https://github.com/penpot/penpot) | Thiết kế bố cục, component và trạng thái UI; handoff SVG/token | Chưa chạy editor trong Lesson2. Có SVG/token chỉnh được; không coi đó là file Penpot native. Khi dùng editor phải lưu file/xuất bản thiết kế thật. |
| [OpenToonz](https://github.com/opentoonz/opentoonz) | Vẽ/kiểm tra chuỗi tư thế và timeline 2D | Chưa chạy editor trong Lesson2. Native PNG poses/GIF được xuất bằng pipeline hiện có. Muốn ghi dùng OpenToonz phải có scene/export/preview thật. |
| [Rive Web](https://github.com/rive-app/rive-wasm) | Nhân vật/UI phản ứng theo state machine khi có asset .riv | Không dùng trong Lesson2; cần asset .riv đã tạo và điều kiện editor/export phù hợp. Không chỉ gắn runtime rồi gọi là có motion. |
| [Theatre.js](https://github.com/theatre-js/theatre) | Authoring timeline/camera nhiều lớp | Không dùng runtime trong Lesson2. Chỉ chọn khi timeline có lợi cho cảnh cụ thể, ghi phiên bản và điều kiện license của phần dùng. |
| [Phaser](https://github.com/phaserjs/phaser) | Scene, physics, input và camera game | Đã có bản local. Lesson2 thực sự dùng Phaser và GIF; giữ lifecycle/input/media độc lập. |
| [Phaser Rex plugins](https://github.com/rexrainbow/phaser3-rex-notes) | Mẫu layout, input, gesture và component Phaser | Phải kiểm tra/pin phiên bản tương thích với Phaser hiện hành trước khi nhập plugin. Repo hiện có nội dung Phaser4; không chép thẳng vào game Phaser3. |
| [PixiJS](https://github.com/pixijs/pixijs) | Renderer cho sprite/layers/canvas nhiều vật tương tác | Đã có local ở các game khác. Không trộn thêm engine vào Lesson2 chỉ để đủ tên thư viện. |
| [Pixi filters](https://github.com/pixijs/filters) | Glow, outline, displacement, VFX trên Pixi | Có vendor trong dự án; chưa dùng trong Lesson2 Phaser. Khi chọn phải khớp bản Pixi và có giới hạn/reduced motion. |
| [GSAP](https://github.com/greensock/GSAP) | Timeline, easing, đường đi và cue điều phối | Có local, dùng ở các game trước. Chọn cho timeline thích hợp; hình tĩnh scale/rotate không thay GIF tư thế người dùng yêu cầu. |
| [Howler](https://github.com/goldfire/howler.js) | SFX/mix/duck/throttle ở lớp feedback chung | Có local. Higgs và ghi âm vẫn theo owner/Audio adapter chung; không đổi provider hoặc phát chồng chỉ vì đổi sound engine. |
| [Hexi](https://github.com/kittykatattack/hexi) | Tham khảo tổ chức game loop, sprite, collision, tween và bài mẫu HTML game | Lưu làm nguồn học mẫu. Không đưa nguyên engine cũ vào app đang có Phaser/Pixi mà chưa thử tương thích. |
| [Three.js](https://github.com/mrdoob/three.js) | Tham khảo/dựng cảnh 3D khi nhiệm vụ thật sự cần | Không dùng cho các hoạt động này; người dùng đã yêu cầu ưu tiên bộ asset hoàn chỉnh, tránh hình khối 3D thô. |
| [Anthropic skills](https://github.com/anthropics/skills) | Quy trình frontend/design/asset và hướng dẫn theo nhiệm vụ | Đọc đúng SKILL.md áp dụng, dùng kết hợp skill cài trong phiên. Không gọi repo là thư viện asset hay tự nhận mọi skill đều đã áp dụng. |
| [Game Studio skill nguồn người dùng](https://github.com/openai/plugins/blob/main/plugins/game-studio/skills/game-studio/SKILL.md) | Nguồn workflow người dùng đã cung cấp | Xác minh đường dẫn/nội dung trước khi dùng; không giả lập nội dung nếu file không truy cập được. Quy tắc dự án hiện hành vẫn áp dụng. |

## Skill map

- **frontend-design:** nhận diện riêng, bố cục, typography và vật liệu UI.
- **interaction-design:** trigger/rules/feedback, thao tác thật, nhịp, trạng thái lỗi và khả năng hủy.
- **imagegen:** tạo/chỉnh raster/pose sheets; giữ native source và alpha, không thay bằng placeholder hình học.
- **design-critique:** xem màn hình/video thật, sửa che chữ/nhân vật/điểm chạm và khả năng hiểu nhiệm vụ.
- **testing/deploy skills khi phù hợp:** kiểm thử đúng lớp, phân biệt source/mock/live/public và tác động học tập chưa đo.

## Lesson2 hiện tại

Năm kit: Explorer xanh/công viên/bản đồ; Who Changed xanh lam/đài quan sát ảnh; Fix the Story san hô-mint/nhà sửa truyện; Sentence Builder aqua/vườn khối chữ; Our Mini Story tím/nhà cây làm sách. Phần dùng chung: Ben/Mia và các biểu cảm đã duyệt, hệ font, câu Higgs rút gọn của bốn game cũ. Builder có audio dạng đầy đủ He is / She is riêng. Runtime thực tế là Phaser + HTML + authored GIF. Các repo authoring còn lại là thư viện quy trình/tham khảo, không bị báo nhầm thành editor đã chạy.
