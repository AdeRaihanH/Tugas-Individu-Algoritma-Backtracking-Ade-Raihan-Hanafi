import time
from datetime import datetime

class KnightsTour:
    def __init__(self, n=5):
        # Ukuran papan N x N (default 5x5 agar eksekusi cepat untuk demonstrasi)
        self.n = n
        # Inisialisasi papan dengan nilai -1 (belum dikunjungi)
        self.board = [[-1 for _ in range(n)] for _ in range(n)]
        self.backtracks = 0
        self.solutions_found = 0
        
        # 8 kemungkinan pergerakan bidak Kuda (L-shape)
        self.move_x = [2, 1, -1, -2, -2, -1, 1, 2]
        self.move_y = [1, 2, 2, 1, -1, -2, -2, -1]

    def print_board(self):
        """Mencetak papan dengan padding agar rapi"""
        for i in range(self.n):
            row_str = ""
            for j in range(self.n):
                val = self.board[i][j]
                if val == -1:
                    row_str += "-- " # Belum terisi
                else:
                    row_str += f"{val:02d} " # Format 2 digit (misal: 00, 01, 05)
            print(row_str.rstrip())

    def is_valid(self, x, y):
        """Mengecek apakah koordinat ada di dalam papan dan belum dikunjungi"""
        return 0 <= x < self.n and 0 <= y < self.n and self.board[x][y] == -1

    def solve(self):
        """Fungsi pembungkus untuk memulai algoritma"""
        # Mulai dari pojok kiri atas (koordinat 0,0) sebagai langkah ke-0
        self.board[0][0] = 0
        
        if self.solve_util(0, 0, 1):
            self.solutions_found += 1
            return True
        return False

    def solve_util(self, curr_x, curr_y, move_i):
        """Fungsi rekursif utama Backtracking"""
        # Goal/End Solution: Jika semua kotak sudah dikunjungi
        if move_i == self.n ** 2:
            return True

        # Coba 8 kemungkinan cabang arah pergerakan kuda
        for i in range(8):
            new_x = curr_x + self.move_x[i]
            new_y = curr_y + self.move_y[i]

            # Jika aman/valid untuk diletakkan bidak
            if self.is_valid(new_x, new_y):
                self.board[new_x][new_y] = move_i

                # Lanjutkan ke langkah berikutnya secara rekursif
                if self.solve_util(new_x, new_y, move_i + 1):
                    return True

                # BACKTRACKING: Jika menemui jalan buntu, batalkan langkah ini
                self.board[new_x][new_y] = -1
                self.backtracks += 1

        # Jika ke-8 arah tidak ada yang berhasil, kembalikan unsolved untuk cabang ini
        return False

if __name__ == "__main__":
    # Inisialisasi objek (Papan 5x5)
    kt_solver = KnightsTour(5)
    
    # Menampilkan state awal papan (-1 artinya kosong)
    print("Initial Board State:")
    kt_solver.print_board()
    print("-" * 14)

    # Memulai pencatatan waktu
    start_dt = datetime.now()
    start_perf = time.perf_counter()

    started_str = start_dt.strftime("%Y-%m-%d %I:%M:%S %p")
    print(f"Started: {started_str}")

    # Eksekusi Algoritma
    if kt_solver.solve():
        print("Solution found")
    else:
        print("No solution exists")

    # Mengakhiri pencatatan waktu
    end_dt = datetime.now()
    end_perf = time.perf_counter()

    stopped_str = end_dt.strftime("%Y-%m-%d %I:%M:%S %p")
    print(f"Stopped: {stopped_str}")
    print(f"solution generated: {kt_solver.solutions_found}")
    print(f"backtracks: {kt_solver.backtracks}")
    
    # Mencetak solusi akhir
    kt_solver.print_board()
    print("-" * 14)

    # Kalkulasi durasi eksekusi secara detail
    elapsed_sec = end_perf - start_perf
    hours = elapsed_sec / 3600
    minutes = elapsed_sec / 60
    seconds = elapsed_sec
    milliseconds = elapsed_sec * 1000

    # Formatting HH:MM:SS.fffffff
    h = int(elapsed_sec // 3600)
    m = int((elapsed_sec % 3600) // 60)
    s = int(elapsed_sec % 60)
    frac = elapsed_sec - int(elapsed_sec)
    frac_str = f"{frac:.7f}"[2:] # Ambil 7 digit di belakang koma
    
    print(f"Elapsed: {h:02d}:{m:02d}:{s:02d}.{frac_str}")
    print(f"in hours       : {hours:.16f}")
    print(f"in minutes     : {minutes:.16f}")
    print(f"in seconds     : {seconds:.7f}")
    print(f"in milliseconds: {milliseconds:.4f}")