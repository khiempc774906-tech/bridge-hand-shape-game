# khai báo thư viện random để sử dụng hàm shuffle() để xáo bài
import random  
# định nghĩa hàm với tham số là cards | Hàm này sẽ nhận danh sách lá bài và trả về kết quả
def hand_shape(cards):
    # tạo từ điển với chất tương ưng với các vị trí
    suit_map = {'spades': 0, 'hearts': 1, 'diamonds': 2, 'clubs': 3}  
    counts = [0, 0, 0, 0]  # bộ đếm tương ứng với các vị trí
    # vòng lặp duyệt qua từng phẩn tử trong cards, mỗi lần lặp biến card nhận một bộ là (rank, suit)
    for card in cards:     
        # lấy phần tử thứ 2 của bộ là chất
        # rồi tra cứu trong từ điển rồi tăng giá trị tương ứng với vị trí trong counts
        counts[suit_map[card[1]]] += 1
    return counts
ranks = ['two','three','four','five','six','seven','eight',
         'nine','ten','jack','queen','king','ace']
suits = ['spades','hearts','diamonds','clubs']
# tạo bộ bài 52 lá tương ứng
deck = [(r, s) for s in suits for r in ranks]  
random.shuffle(deck) # xáo trộn trong deck
hand = deck[:13]  # lấy tối đa 13 phần tử trong deck
print("[") 
# dùng enumerate để lấy chỉ số bắt đầu từ 0 
# tách (r, s) trong hand thành 2 biến
for i, (r, s) in enumerate(hand):
    # in bài được phát với định dạng f-string 
    # in dấu phẩy nếu i < 12
    print(f"    ('{r}', '{s}'){',' if i < 12 else ''}")
print("]")
print(hand_shape(hand))
