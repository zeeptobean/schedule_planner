SAMPLE_HTML = """
<div class="panel-body">
    <div class="row">
      <div class="col-sm-2">
        <span data-bind="text: maxCredits">Số tín chỉ tối đa:</span>
      </div>
      <div class="col-sm-1">
        <span data-bind="text: svDetails().SoTCMax">22</span>
      </div>
      <div class="col-sm-2">
        <span data-bind="text: maxSubject">Số môn học tối đa:</span>
      </div>
      <div class="col-sm-1">
        <span data-bind="text: svDetails().SoMonMax">6</span>
      </div>
    </div>
    <div class="row">
      <div class="col-sm-2">
        <span data-bind="text: regCredits">Số tín chỉ đăng ký:</span>
      </div>
      <div class="col-sm-1">
        <span data-bind="text: svDetails().SoTCDaDK">0</span>
      </div>
      <div class="col-sm-2">
        <span data-bind="text: regSubject">Số môn đã đăng ký:</span>
      </div>
      <div class="col-sm-1">
        <span data-bind="text: svDetails().SoMonDaDK">0</span>
      </div>
    </div>
  </div>
<table id="tblSinhVien" class="table table-striped table-bordered">
    <thead>
      <tr>
        <th class="text-center" style="width: 40px;">STT</th>
        <th class="text-center" style="width: 70px;">Mã MH</th>
        <th class="text-center">Tên MH</th>
        <th class="text-center" style="width: 100px;">Lớp</th>
        <th class="text-center" style="width: 60px;"><span data-bind="tooltip: { title: 'Số tín chỉ' }" data-original-title="" title="">Số TC</span></th>

        <th class="text-center" style="width: 100px;">Lịch LT</th>
        <th class="text-center" style="width: 100px;">Lịch TH</th>

        <th class="text-center" style="width: 40px;" data-bind="visible: svDetails().LoaiSV == 'CLC'">
          <span data-bind="tooltip: { title: 'Học bằng Tiếng Anh' }" data-original-title="" title="">TA</span>
        </th>

        <th class="text-center" style="width: 70px;"><span data-bind="tooltip: { title: 'Số SV dự kiến' }" data-original-title="" title="">Dự kiến</span></th>
        <th class="text-center" style="width: 70px; display: none;" data-bind="visible: $root.ok">
          <span data-bind="tooltip: { title: 'Số SV đã đăng ký' }" data-original-title="" title="">Đã ĐK</span>
        </th>

        
      </tr>
    </thead>
    <tbody data-bind="foreach: dsChuaDangKy">
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">1</td>
        <td class="text-center" data-bind="text: KyHieu">CSC15007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thống kê máy tính và ứng dụng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24CNTThuc</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">2</td>
        <td class="text-center" data-bind="text: KyHieu">CSC15011</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn ngôn ngữ học thống kê và ứng dụng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24CNTThuc</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">3</td>
        <td class="text-center" data-bind="text: KyHieu">CSC15012</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Ứng dụng xử lý ngôn ngữ tự nhiên trong doanh nghiệp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24CNTThuc</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">4</td>
        <td class="text-center" data-bind="text: KyHieu">CSC15002</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Bảo mật cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24CNTThuc-MMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">5</td>
        <td class="text-center" data-bind="text: KyHieu">CSC15003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Mã hóa ứng dụng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24CNTThuc-MMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">6</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10108</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Trực quan hóa dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">7</td>
        <td class="text-center" data-bind="text: KyHieu">CSC12001</td>
        <td class="text-left">
          <span data-bind="text: TenMH">An toàn và bảo mật dữ liệu trong hệ thống thông tin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">8</td>
        <td class="text-center" data-bind="text: KyHieu">CSC12004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phân tích thiết kế hệ thống thông tin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">9</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10108</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Trực quan hóa dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">10</td>
        <td class="text-center" data-bind="text: KyHieu">CSC12001</td>
        <td class="text-left">
          <span data-bind="text: TenMH">An toàn và bảo mật dữ liệu trong hệ thống thông tin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">11</td>
        <td class="text-center" data-bind="text: KyHieu">CSC12004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phân tích thiết kế hệ thống thông tin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24HTTT2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">12</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Khai thác dữ liệu và ứng dụng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHDL</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">13</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10108</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Trực quan hóa dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHDL1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">14</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn học máy</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHDL1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">15</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10108</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Trực quan hóa dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHDL2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">16</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn học máy</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHDL2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">17</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhận dạng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">18</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14118</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn Dữ liệu lớn</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHMT1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">19</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14118</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn Dữ liệu lớn</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KHMT2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">20</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13001</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Lập trình Windows</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">21</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phân tích và quản lý yêu cầu phần mềm</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">22</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13009</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phát triển phần mềm cho thiết bị di động</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">23</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13010</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thiết kế phần mềm</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM1</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">24</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13001</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Lập trình Windows</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">25</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phân tích và quản lý yêu cầu phần mềm</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">26</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13009</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phát triển phần mềm cho thiết bị di động</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">27</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13010</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thiết kế phần mềm</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM2</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">28</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13009</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phát triển phần mềm cho thiết bị di động</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM3</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">29</td>
        <td class="text-center" data-bind="text: KyHieu">CSC13010</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thiết kế phần mềm</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24KTPM3</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">30</td>
        <td class="text-center" data-bind="text: KyHieu">CSC11003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Lập trình mạng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24MMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">31</td>
        <td class="text-center" data-bind="text: KyHieu">CSC11006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn điện toán đám mây</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24MMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">32</td>
        <td class="text-center" data-bind="text: KyHieu">CSC11007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Nhập môn DevOps</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24MMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">33</td>
        <td class="text-center" data-bind="text: KyHieu">CSC16003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Phân tích thống kê dữ liệu nhiều biến</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24TGMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">34</td>
        <td class="text-center" data-bind="text: KyHieu">CSC16004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thị giác máy tính</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24TGMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">35</td>
        <td class="text-center" data-bind="text: KyHieu">CSC16101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Đồ họa ứng dụng</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24TGMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">36</td>
        <td class="text-center" data-bind="text: KyHieu">CSC16109</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Ứng dụng xử lý ảnh số và video số</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">24TGMT</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">37</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C01</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">38</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C01</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">39</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">40</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">41</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">42</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C02</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">43</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C02</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">44</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C02</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T3 07:30-09:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">45</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C02</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">46</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C03</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">47</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C03</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">48</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C03</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T4 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">49</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C03</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">50</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C03</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 15:30-17:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">51</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C04</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">52</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C04</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">53</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C04</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T3 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">54</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C04</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">55</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C04</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">56</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C05</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">57</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C05</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">58</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10006</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở dữ liệu</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C05</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T4 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">59</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C05</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">60</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C06</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">61</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00101</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Triết học Mác - Lênin</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C06</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">62</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C06</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">63</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C06</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T5 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">64</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở trí tuệ nhân tạo</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C07</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">65</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C07</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">66</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C08</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">67</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C08</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">68</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở trí tuệ nhân tạo</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C08</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">69</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Xác suất thống kê</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C08</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T5 07:30-09:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">80</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/80</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">70</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C09</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">71</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C09</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">72</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở trí tuệ nhân tạo</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C09</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">73</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C10</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">74</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C10</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">75</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở trí tuệ nhân tạo</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C10</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">76</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00022</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Thể dục 2</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C11</td>
        <td class="text-center" data-bind="text: SoTinChi">2</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">77</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10007</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Hệ điều hành</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C11</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">78</td>
        <td class="text-center" data-bind="text: KyHieu">CSC14003</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cơ sở trí tuệ nhân tạo</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">25C11</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">50</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/50</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">79</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C01</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">80</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T5 07:30-09:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">81</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00050</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Toán học tổ hợp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">82</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C01</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T5 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">83</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C02</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">84</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C02</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">85</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00050</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Toán học tổ hợp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C02</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">86</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C02</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 15:30-17:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">87</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C03</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">88</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C03</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">89</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C03</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T4 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">90</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C04</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">91</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C04</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 09:30-11:10 <br>T6 09:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 07:30-09:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">92</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00050</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Toán học tổ hợp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C04</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">93</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C05</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">94</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C05</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T7 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">95</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00050</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Toán học tổ hợp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C05</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">96</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C05</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T7 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T3 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">97</td>
        <td class="text-center" data-bind="text: KyHieu">BAA00004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Pháp luật đại cương</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C06</td>
        <td class="text-center" data-bind="text: SoTinChi">3</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">98</td>
        <td class="text-center" data-bind="text: KyHieu">MTH00050</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Toán học tổ hợp</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C06</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T5 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH"></td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">100</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/100</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">99</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C06</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">100</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C07</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-09:10 <br>T6 07:30-09:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 09:30-11:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">101</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C07</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T6 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">102</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C08</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T2 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 15:30-17:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">103</td>
        <td class="text-center" data-bind="text: KyHieu">PHY00005</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Vật lý đại cương 1</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C08</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T4 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA" style="display: none;">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">75</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/75</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">104</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C09</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T3 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T5 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">105</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C10</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T4 07:30-11:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 13:30-15:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    
      <tr data-bind="style: { 'background-color': MaLopSH === $root.svDetails().MaLopSH ? 'beige' : '', opacity: HetCho ? 0.5 : '' },
                     attr: { title: HetCho ? 'Lớp học phần đã đủ số lượng đăng ký' : '' }" title="">
        <td class="text-center" data-bind="text: $index() + 1">106</td>
        <td class="text-center" data-bind="text: KyHieu">CSC10004</td>
        <td class="text-left">
          <span data-bind="text: TenMH">Cấu trúc dữ liệu và giải thuật</span>
          <span class="text-danger" data-bind="visible: HetCho" style="display: none;">(Hết chỗ)</span>
        </td>
        <td class="text-center" data-bind="text: MaLopHP">26C11</td>
        <td class="text-center" data-bind="text: SoTinChi">4</td>

        <td class="text-center" data-bind="html: LichHocLT">T6 13:30-17:10 </td>
        <td class="text-center" data-bind="html: LichHocTH">T2 07:30-09:30</td>

        <td class="text-center" data-bind="visible: $parent.svDetails().LoaiSV == 'CLC'">
          <i class="fas fa-check-circle text-success" data-bind="visible: HocBangTA">
        </i></td>

        <td class="text-center" data-bind="text: SoSVDK">55</td>
        <td class="text-center" data-bind="text: SoSVTT, visible: $root.ok" style="display: none;">0/55</td>
        
        
      </tr>
    </tbody>
  </table>
"""
