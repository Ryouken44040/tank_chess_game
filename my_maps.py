import my_tank

class Map:
    def __init__(self, Size, Wall=None):
        """マップクラスの初期化
        Args:
            Size: マップのサイズ（正方形の1辺の長さ）
            Wall: 壁の座標リスト [(x, y), ...]
        """
        self.Size = Size
        # Wallが指定されなければ空リスト
        self.Wall = Wall if Wall is not None else []
    
    def genelate_map(self):
        """壁リストから2次元マップリストを生成する
        Returns:
            2次元リスト。0=空、1=壁
        """
        # 各行を独立したリストとして生成（参照共有バグを修正）
        map_list = []
        for j in range(self.Size):
            row = []
            for i in range(self.Size):
                row.append(0)
            map_list.append(row)
        
        # 壁の座標を2次元リストに反映
        for l in self.Wall:
            map_list[l[0]][l[1]] = 1
        return map_list


# 1st class nothing:0 wall:1 black:2 white:3
# 2nd tank's class leader:0 light:1 midle:2 heavy:3 destroyer:4 mortar:5
# 3rd direction
now_map_size, now_map, now_tanks = 0, 0, 0

# --- Map 1 の定義 ---
map_1_size = 16
# Mapインスタンスを作成し、壁の座標リストを渡す
map_1 = Map(map_1_size, [
    (1,1),(1,4),(1,5),
    (2,1),(2,4),(2,5),(2,11),(2,12),
    (3,1),(3,4),
    (4,7),(4,8),
    (5,6),(5,7),(5,8),(5,9),(5,10),(5,13),(5,14),
    (6,2),(6,3),(6,14),
    (7,2),(7,3),(7,4),
    (8,11),(8,12),(8,13),
    (9,1),(9,12),(9,13),
    (10,1),(10,2),(10,5),(10,6),(10,7),(10,8),(10,9),
    (11,7),(11,8),
    (12,11),(12,14),
    (13,3),(13,4),(13,10),(13,11),(13,14),
    (14,10),(14,11),(14,14)
])
map_1_tanks = [
    my_tank.Tank(4,1,0,3,4,0), my_tank.Tank(7,1,0,2,4,0), my_tank.Tank(9,1,0,0,4,0),
    my_tank.Tank(11,1,0,2,4,0), my_tank.Tank(14,1,0,3,4,0),
    my_tank.Tank(4,3,0,1,4,0), my_tank.Tank(7,3,0,1,4,0), my_tank.Tank(9,3,0,2,4,0),
    my_tank.Tank(11,3,0,1,4,0), my_tank.Tank(14,3,0,1,4,0),
    my_tank.Tank(3,14,1,1,0,0), my_tank.Tank(6,14,1,1,0,0), my_tank.Tank(8,14,1,2,0,0),
    my_tank.Tank(10,14,1,1,0,0), my_tank.Tank(13,14,1,1,0,0),
    my_tank.Tank(3,16,1,3,0,0), my_tank.Tank(6,16,1,2,0,0), my_tank.Tank(8,16,1,0,0,0),
    my_tank.Tank(10,16,1,2,0,0), my_tank.Tank(13,16,1,3,0,0)
]

# --- Map 2 の定義 ---
map_2_size = 20
map_2 = Map(map_2_size, [(10,1),(10,2),(10,3),(10,4),(10,5),(10,6),(10,7),(10,8),(10,9)])
# Map2もMapインスタンスとして定義（既存の2次元リストから壁座標を抽出）

map_2_tanks = [
    my_tank.Tank(4,1,0,3,0,0), my_tank.Tank(7,1,0,2,1,0), my_tank.Tank(9,1,0,0,2,0),
    my_tank.Tank(11,1,0,2,3,0), my_tank.Tank(14,1,0,3,4,0),
    my_tank.Tank(4,3,0,1,5,0), my_tank.Tank(7,3,0,1,6,0), my_tank.Tank(9,3,0,2,7,0),
    my_tank.Tank(11,3,0,1,4,0), my_tank.Tank(14,3,0,1,4,0),
    my_tank.Tank(3,14,1,1,0,1), my_tank.Tank(6,14,1,1,0,0), my_tank.Tank(8,14,1,2,0,0),
    my_tank.Tank(10,14,1,1,0,0), my_tank.Tank(13,14,1,1,0,0),
    my_tank.Tank(3,16,1,3,0,0), my_tank.Tank(6,16,1,2,4,0), my_tank.Tank(8,16,1,4,0,0),
    my_tank.Tank(10,16,1,2,0,0), my_tank.Tank(13,16,1,5,0,0),
    my_tank.Tank(18,16,0,0,4,0),my_tank.Tank(19,1,1,0,0,0)
]