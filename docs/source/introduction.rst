Bài 12: Phần mềm thiết kế đồ họa
=================================

Sau bài học này, em sẽ:

* Biết được khái niệm về thiết kế đồ họa, phân biệt được đồ họa véc-tơ và đồ họa điểm ảnh.
* Sử dụng được các chức năng cơ bản của phần mềm thiết kế đồ họa Inkscape để vẽ hình đơn giản.

1. Thiết kế đồ họa
------------------

Hoạt động 1. So sánh giữa ảnh chụp và hình vẽ
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Thảo luận về sự khác nhau giữa ảnh chụp và hình vẽ bằng phần mềm.

Thiết kế đồ họa (graphic design) là quá trình thiết kế các thông điệp truyền thông bằng hình ảnh; giải quyết vấn đề thị giác thông qua sự kết hợp giữa hình ảnh, kiểu chữ với ý tưởng để truyền tải thông tin đến người xem.

Có hai loại đồ họa cơ bản: đồ họa điểm ảnh (bitmap) và đồ họa véc-tơ (vector).

* Trong đồ họa điểm ảnh, hình ảnh được tạo thành từ các điểm ảnh (pixel), mỗi điểm ảnh có màu riêng.
* Trong đồ họa véc-tơ, hình ảnh được xác định theo đường nét, mỗi đường có điểm đầu và điểm cuối, được tính bằng một phương trình toán học.

Ảnh chụp có độ chi tiết cao, đa dạng về màu sắc nhưng có thể bị nhòe khi phóng to. Hình vẽ bằng phần mềm thường là tổ hợp từ các hình khối đơn giản, số màu ít và giữ nguyên độ nét khi phóng to hay thu nhỏ.

So sánh giữa đồ họa điểm ảnh và đồ họa véc-tơ:

.. list-table::
   :header-rows: 1
   :widths: 50 50

   * - Đồ họa điểm ảnh
     - Đồ họa véc-tơ
   * - Định nghĩa bằng tập điểm.
     - Định nghĩa bằng phương trình toán học.
   * - Phù hợp chỉnh sửa ảnh, nhiều chi tiết, màu sắc liền mạch và chân thực.
     - Phù hợp tạo logo, minh họa và bản vẽ kĩ thuật.
   * - Phóng to có ảnh hưởng chất lượng hình.
     - Có thể co dãn mà không bị vỡ hình.
   * - Ảnh lớn, độ chi tiết cao tương ứng tệp có kích thước lớn.
     - Tạo bản vẽ với kích thước tùy ý; độ lớn tệp không phụ thuộc trực tiếp vào kích thước hiển thị.
   * - Không thể chuyển sang đồ họa véc-tơ mà giữ nguyên chất lượng.
     - Dễ dàng chuyển sang đồ họa điểm ảnh.

**Ghi nhớ**

* Thiết kế đồ họa là tạo ra sản phẩm bằng hình ảnh, chữ để truyền tải thông tin đến người xem.
* Hai loại đồ họa là đồ họa điểm ảnh (bitmap) và đồ họa véc-tơ.

**Câu hỏi**

1. Ảnh chụp là loại đồ họa nào?
2. Tại sao sử dụng đồ họa véc-tơ phù hợp hơn dùng đồ họa điểm ảnh khi thiết kế logo?

2. Phần mềm đồ họa
------------------

Hoạt động 2. Phần mềm đồ họa
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Minh muốn thiết kế logo cho câu lạc bộ bóng đá của trường nhưng bạn ấy không biết bắt đầu từ đâu. Theo em, Minh cần những gì?

Để tạo ra một logo, trước tiên bạn Minh cần có phần mềm thiết kế đồ họa cài trên máy tính. Có hai loại phần mềm đồ họa:

* Phần mềm tạo, chỉnh sửa hình véc-tơ: Adobe Illustrator, CorelDRAW, Inkscape,...
* Phần mềm xử lí ảnh bitmap: Adobe Photoshop, GIMP,...

Inkscape, GIMP là các phần mềm được sử dụng miễn phí. Tùy vào tính chất của công việc cần chọn loại phần mềm phù hợp. Ví dụ: để thiết kế các sản phẩm cần in với kích thước đa dạng như logo, biển quảng cáo,... thì chọn phần mềm Inkscape; để xử lí ảnh dùng phần mềm GIMP.

a) Tải và cài đặt phần mềm
~~~~~~~~~~~~~~~~~~~~~~~~~~

Tải phần mềm tại địa chỉ:

https://inkscape.org/release/inkscape-1.0/

Chọn phiên bản tương ứng với hệ điều hành đang sử dụng (Windows 32/64 bits, MacOS,...) để tải về máy. Sau khi tải xong, cài đặt theo hướng dẫn.

b) Giao diện của Inkscape
~~~~~~~~~~~~~~~~~~~~~~~~~

Nháy đúp chuột vào biểu tượng Inkscape để khởi động phần mềm.

**Thanh bảng chọn (Menu bar):** Chứa các lệnh thường dùng liên quan đến tệp tin, các lệnh tạo và biến đổi đối tượng.

**Hộp công cụ (Tool box):** Chứa các công cụ để khởi tạo, vẽ, điều chỉnh các đối tượng. Đây là các công cụ làm việc chính, cơ bản của phần mềm.

**Thanh điều khiển thuộc tính (Tool control bar):** Chứa thuộc tính của đối tượng đang được lựa chọn. Các thuộc tính này thay đổi theo đối tượng đang chọn.

**Hộp thoại lệnh:** Chứa các hộp thoại phục vụ việc thiết lập và thực hiện lệnh.

**Các nút lệnh nhanh:** Cung cấp các nút lệnh thường dùng để thao tác nhanh.

**Trang in:** Phần trang tương ứng với kích thước khi in của sản phẩm.

**Vùng làm việc (Canvas):** Là toàn bộ phần nền trắng, nơi thực hiện việc thêm các đối tượng vào hình vẽ.

**Bảng màu (Color Palette):** Chứa các màu có sẵn để thiết lập màu tô và màu vẽ của đối tượng.

**Thanh trạng thái (Status bar):** Chứa các chỉ báo kiểu, lớp hiện tại, vị trí con trỏ, mức thu phóng hiện tại, thay đổi kích thước của đối tượng,...

**Thanh thiết lập chế độ kết dính:** Dùng để thiết lập chế độ kết dính trong quá trình tạo và chỉnh sửa đối tượng.

**Ghi nhớ**

* Có hai loại phần mềm đồ họa: phần mềm tạo, chỉnh sửa hình véc-tơ và phần mềm xử lí ảnh bitmap.
* Inkscape là phần mềm miễn phí để tạo, chỉnh sửa sản phẩm đồ họa véc-tơ.

**Câu hỏi**

1. Cần thiết kế một bộ các sản phẩm bút, sổ, danh thiếp, bì thư, túi giấy. Theo em nên dùng phần mềm nào?

   A. Photoshop.

   B. Inkscape.

2. Em hãy cho biết có thể vẽ hình vào đâu trên màn hình làm việc của Inkscape?

   A. Toàn bộ vùng làm việc.

   B. Trang in.

3. Các đối tượng đồ họa của hình vẽ
-----------------------------------

Hoạt động 3. Sắp xếp các đối tượng
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Nếu chúng ta có một quả dưa hấu và một quả cam ở trên bàn, xác định xem cần sắp xếp hai quả này như thế nào để:

a) Nhìn thấy đủ cả hai quả, không quả nào bị che khuất.

b) Chỉ nhìn thấy quả dưa hấu.

c) Nhìn thấy đủ quả cam, quả dưa hấu bị che khuất một phần.

d) Nhìn thấy đủ quả dưa hấu, quả cam bị che khuất một phần.

Khi khởi động Inkscape, phần mềm sẽ mở một tệp trống và sẵn sàng để vẽ hình. Em cũng có thể tạo tệp mới bằng lệnh File/New... hoặc nhấn tổ hợp phím Ctrl + N.

Các đối tượng được thêm vào hình bằng cách tạo ra các bản sao của các đối tượng có trong vùng làm việc hoặc bằng cách chọn công cụ từ hộp công cụ và vẽ vào vùng làm việc. Các đối tượng sẽ xuất hiện theo thứ tự lớp: đối tượng vẽ trước sẽ ở lớp dưới, đối tượng này có thể bị che khuất toàn bộ hay một phần bởi các đối tượng vẽ sau ở lớp trên.

Để thêm các đối tượng có sẵn trên hộp công cụ như hình chữ nhật, hình vuông, hình tròn, hình elip, cung tròn, ngôi sao, đa giác, hình xoắn ốc hoặc vẽ đối tượng tự do hay chèn chữ,... ta thực hiện ba bước:

**Bước 1:** Chọn công cụ tương ứng trên hộp công cụ.

Một số công cụ có sẵn trong hộp công cụ:

* Hình vuông, hình chữ nhật.
* Hình tròn, hình elip.
* Hình đa giác, hình sao.
* Bút vẽ.
* Văn bản.

**Bước 2:** Chỉnh tùy chọn trong thanh điều khiển thuộc tính nếu cần.

**Bước 3:** Xác định vị trí hình vẽ trong vùng làm việc, kéo thả chuột để vẽ hình.

Ta có thể chọn đối tượng trên hình vẽ bằng cách chọn công cụ Select trong hộp công cụ rồi nháy chuột vào đối tượng. Đối tượng được chọn có thể di chuyển, phóng to, thu nhỏ, xoay, thay đổi thứ tự lớp hay tô màu,...

Để chọn màu cho một đối tượng, ta cần xác định màu tô (Fill Color) và màu vẽ (Stroke Color). Ta chọn màu tô và màu vẽ trên bảng màu. Lưu ý: để chọn màu vẽ cần nhấn giữ phím Shift khi nháy chuột chọn màu.

Sau khi hoàn thành việc vẽ hình, em lưu tệp bằng lệnh File/Save hoặc nhấn tổ hợp phím Ctrl + S. Phần mềm Inkscape lưu lại sản phẩm đã tạo dưới dạng tệp hình véc-tơ có phần mở rộng là .svg.

**Ghi nhớ**

* Mỗi hình vẽ bao gồm các đối tượng đồ họa.
* Các đối tượng xuất hiện theo thứ tự lớp: đối tượng vẽ trước ở lớp dưới, các đối tượng vẽ sau ở lớp trên. Ta có thể thay đổi thứ tự lớp của đối tượng.

**Câu hỏi**

Theo em, thanh công cụ nào được sử dụng nhiều nhất trong Inkscape?

A. Bảng màu.

B. Thanh thiết lập chế độ kết dính.

C. Thanh điều khiển thuộc tính.

D. Hộp công cụ.

4. Thực hành
------------

Nhiệm vụ 1. Vẽ một bông hoa
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Bước 1:** Chọn công cụ hình tròn và hình elip trên hộp công cụ, vẽ hình tròn và hình elip làm đài hoa và cánh hoa, chọn màu bông hoa ở bảng màu.

**Bước 2:** Chọn hình elip rồi nháy nút phải chuột, chọn Duplicate để có các bản sao của cánh hoa.

**Bước 3:** Quay cánh hoa và di chuyển đến vị trí phù hợp.

* Chọn công cụ Select trên hộp công cụ.
* Nháy chuột lên một cánh hoa. Nháy lần thứ nhất để hiển thị chế độ phóng to, thu nhỏ; nháy lần thứ hai để hiển thị chế độ quay.
* Nháy chuột vào các mũi tên, kéo thả chuột để điều chỉnh cánh hoa quay hướng phù hợp.
* Nháy chuột vào cánh hoa và di chuyển đến vị trí phù hợp.

Nhiệm vụ 2. Vẽ Quốc kì Việt Nam
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Bước 1:** Vẽ ngôi sao 5 cánh.

* Chọn công cụ hình sao trên hộp công cụ.
* Trên thanh điều khiển thuộc tính, chọn nút lệnh hình sao, đặt giá trị Corners là 5 và Spoke ratio là 0.4.
* Vẽ hình và tô màu vàng cho ngôi sao (quay cho thẳng nếu cần).

**Bước 2:** Vẽ hình chữ nhật tỉ lệ rộng và dài là 2 : 3, tô nền màu đỏ. Vì hình chữ nhật sẽ nằm phía dưới nên di chuyển ngôi sao vào giữa hình chữ nhật thì ngôi sao sẽ bị che khuất.

**Bước 3:** Đưa hình chữ nhật xuống lớp dưới.

* Chọn công cụ Select.
* Chọn hình chữ nhật.
* Nháy vào nút lệnh đưa hình chữ nhật xuống lớp dưới.

5. Luyện tập
------------

**Bài 1.** Sau khi vẽ một hình tròn trong Inkscape, thực hiện liên tục các thao tác sau:

* Nháy vào công cụ Select trên hộp công cụ, nháy chuột lên hình tròn.
* Nháy chuột chọn lần lượt các màu trên bảng màu.
* Giữ phím Shift và nháy chuột vào một màu trên bảng màu.

Em hãy xác định xem kết quả hình tròn sẽ có màu sắc như thế nào.

**Bài 2.** Để thay đổi ngôi sao thành một khối lập phương, em sẽ tìm công cụ ở đâu?

A. Bảng màu.

B. Thanh điều khiển thuộc tính.

C. Hộp công cụ.

D. Hộp thoại lệnh.

6. Vận dụng
-----------

**Bài 1.** Hãy vẽ Quốc kì các nước: Thái Lan, Lào, Myanmar và Anh.

**Bài 2.** Hãy vẽ các hình sau bằng các hình cơ bản.
