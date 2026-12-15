"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    # HOAN_THIEN
    ket_qua = []
    for n in cac_n:
        ds_list = list(range(n))
        ds_linked = LinkedQueue()
        for i in range(n):
            ds_linked.enqueue(i)
        ds_deque = deque(range(n))

        def xa_list():
            while ds_list:
                ds_list.pop(0)

        def xa_linked():
            while not ds_linked.is_empty():
                ds_linked.dequeue()

        def xa_deque():
            while ds_deque:
                ds_deque.popleft()

        ms_list = round(timeit.Timer(xa_list).timeit(number=1) * 1000, 1)
        ms_linked = round(timeit.Timer(xa_linked).timeit(number=1) * 1000, 1)
        ms_deque = round(timeit.Timer(xa_deque).timeit(number=1) * 1000, 1)

        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
