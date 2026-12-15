"""Phần 1 (AI-0): bộ kiểm thử tự viết cho FR-01, FR-02, FR-03.
Chạy: python -m pytest -q test_cua_toi.py
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_bien_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0

    da_bao_loi_peek = False
    try:
        q.peek()
    except IndexError as exc:
        da_bao_loi_peek = str(exc) == "hàng đợi rỗng"
    assert da_bao_loi_peek is True

    da_bao_loi_dequeue = False
    try:
        q.dequeue()
    except IndexError as exc:
        da_bao_loi_dequeue = str(exc) == "hàng đợi rỗng"
    assert da_bao_loi_dequeue is True

    # Thêm 1 phần tử rồi lấy hết -> head và tail đều phải về None
    q.enqueue("X1")
    assert q.size() == 1
    assert q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None

    # Lấy hết rồi thêm lại vẫn hoạt động bình thường
    q.enqueue("X2")
    q.enqueue("X3")
    assert q.to_list() == ["X2", "X3"]
    assert q.size() == 2


def test_queue_roi_hang_cac_vi_tri_bien():
    # Xoá node duy nhất
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None
    assert q1.tail is None
    assert q1.roi_hang("A") is False

    # Xoá đầu, giữa, cuối và phần tử không tồn tại
    q2 = LinkedQueue()
    for val in ["A", "B", "C", "D"]:
        q2.enqueue(val)

    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "D"]
    assert q2.head.value == "B"
    assert q2.size() == 3

    assert q2.roi_hang("C") is True
    assert q2.to_list() == ["B", "D"]
    assert q2.size() == 2

    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["B"]
    assert q2.tail.value == "B"
    assert q2.size() == 1

    assert q2.roi_hang("KHONG_CO") is False
    assert q2.to_list() == ["B"]
    assert q2.size() == 1


def test_stack_bien_rong_push_pop_peek_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    loi_pop = False
    try:
        s.pop()
    except IndexError as exc:
        loi_pop = str(exc) == "ngăn xếp rỗng"
    assert loi_pop is True

    loi_peek = False
    try:
        s.peek()
    except IndexError as exc:
        loi_peek = str(exc) == "ngăn xếp rỗng"
    assert loi_peek is True

    s.push("L1")
    s.push("L2")
    assert s.size() == 2
    # peek không được lấy phần tử ra
    assert s.peek() == "L2"
    assert s.size() == 2

    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None

    # Dùng lại sau clear và lấy hết rồi thêm lại
    s.push("L3")
    assert s.pop() == "L3"
    assert s.is_empty() is True
    s.push("L4")
    assert s.peek() == "L4"
    assert s.size() == 1


def test_lich_sac_trung_va_huy_khong_ton_tai():
    lich = LichSac()
    lich.dat_lich("51K-123.45")

    trung = False
    try:
        lich.dat_lich("51K-123.45")
    except ValueError as exc:
        trung = str(exc) == "Xe đã có lịch sạc"
    assert trung is True
    assert lich.ds_lich == ["51K-123.45"]

    assert lich.huy_lich("30A-999.99") is False
    assert lich.ds_lich == ["51K-123.45"]


def test_lich_sac_hoan_tac_va_lam_lai_nhieu_buoc():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None

    lich.dat_lich("51K-101.01")
    lich.dat_lich("51K-102.02")
    lich.dat_lich("51K-103.03")
    assert lich.huy_lich("51K-102.02") is True
    assert lich.ds_lich == ["51K-101.01", "51K-103.03"]

    # Hoàn tác huỷ -> xe quay lại đúng vị trí cũ (index 1)
    assert lich.hoan_tac() == "51K-102.02"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-103.03"]

    # Hoàn tác đặt xe cuối
    assert lich.hoan_tac() == "51K-103.03"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02"]

    # Làm lại hai bước vừa hoàn tác
    assert lich.lam_lai() == "51K-103.03"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-103.03"]
    assert lich.lam_lai() == "51K-102.02"
    assert lich.ds_lich == ["51K-101.01", "51K-103.03"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-101.01")
    lich.dat_lich("51K-102.02")
    assert lich.hoan_tac() == "51K-102.02"
    assert lich.ds_lich == ["51K-101.01"]

    # Thao tác mới thành công phải xoá các thao tác đang chờ làm lại
    lich.dat_lich("51K-103.03")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-101.01", "51K-103.03"]
