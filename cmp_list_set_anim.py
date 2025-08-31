from manim import *
import hashlib

class ListVsSetSearch(Scene):
    def construct(self):
        # タイトル
        title = Text("List vs Set: 要素検索の比較", font_size=48)
        subtitle = Text("in演算子の内部動作", font_size=24, color=GRAY)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title), Write(subtitle))
        self.wait(1)
        self.play(FadeOut(title), FadeOut(subtitle))
        
        # 検索する値
        search_value = 7
        search_text = Text(f"検索する値: {search_value}", font_size=36, color=YELLOW)
        search_text.to_edge(UP)
        self.play(Write(search_text))
        
        # リストとセットのデータ
        data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9]
        unique_data = list(set(data))[:8]  # 重複を除いて8要素に
        
        # Part 1: List の検索
        self.show_list_search(data, search_value)
        
        # 画面をクリア
        self.clear()
        self.add(search_text)
        
        # Part 2: Set の検索
        self.show_set_search(unique_data, search_value)
        
        # Part 3: パフォーマンス比較
        self.clear()
        self.show_performance_comparison()
    
    def show_list_search(self, data, search_value):
        # リストのタイトル
        list_title = Text("List の線形探索", font_size=36, color=BLUE)
        list_title.shift(UP * 2.5)
        self.play(Write(list_title))
        
        # リストの視覚化
        list_group = VGroup()
        list_boxes = []
        
        for i, val in enumerate(data):
            box = Square(side_length=0.6)
            num = Text(str(val), font_size=24)
            num.move_to(box.get_center())
            element = VGroup(box, num)
            
            if i == 0:
                element.shift(LEFT * 4.5)
            else:
                element.next_to(list_boxes[-1], RIGHT, buff=0.1)
            
            list_boxes.append(element)
            list_group.add(element)
        
        self.play(Create(list_group))
        self.wait(0.5)
        
        # 検索カウンター
        counter_text = Text("比較回数: ", font_size=24)
        counter_num = Text("0", font_size=24, color=ORANGE)
        counter = VGroup(counter_text, counter_num).arrange(RIGHT)
        counter.shift(DOWN * 2)
        self.play(Write(counter))
        
        # 検索ポインター
        pointer = Arrow(start=UP*0.3, end=DOWN*0.3, color=RED, stroke_width=8)
        pointer.next_to(list_boxes[0], UP)
        self.play(Create(pointer))
        
        # 線形探索のアニメーション
        comparisons = 0
        found_index = -1
        
        for i, val in enumerate(data):
            comparisons += 1
            
            # ポインターを移動
            if i > 0:
                self.play(
                    pointer.animate.next_to(list_boxes[i], UP),
                    run_time=0.3
                )
            
            # 比較をハイライト
            self.play(
                list_boxes[i][0].animate.set_fill(YELLOW, opacity=0.3),
                counter_num.animate.become(
                    Text(str(comparisons), font_size=24, color=ORANGE).next_to(counter_text, RIGHT)
                ),
                run_time=0.3
            )
            
            # 値をチェック
            if val == search_value:
                # 見つかった！
                self.play(
                    list_boxes[i][0].animate.set_fill(GREEN, opacity=0.5),
                    list_boxes[i][1].animate.set_color(GREEN),
                    run_time=0.5
                )
                
                found_text = Text("見つかった！", font_size=32, color=GREEN)
                found_text.shift(DOWN * 1)
                self.play(Write(found_text))
                found_index = i
                break
            else:
                # 見つからない、次へ
                self.play(
                    list_boxes[i][0].animate.set_fill(RED, opacity=0.2),
                    run_time=0.2
                )
        
        # 結果表示
        result_text = Text(
            f"要素数: {len(data)}  比較回数: {comparisons}",
            font_size=28,
            color=WHITE
        )
        result_text.shift(DOWN * 3)
        self.play(Write(result_text))
        self.wait(2)
    
    def show_set_search(self, data, search_value):
        # セットのタイトル
        set_title = Text("Set のハッシュテーブル探索", font_size=36, color=GREEN)
        set_title.shift(UP * 2.5)
        self.play(Write(set_title))
        
        # ハッシュテーブルの視覚化（簡略版）
        hash_table_size = 10
        hash_table = VGroup()
        hash_boxes = []
        
        # ハッシュテーブルを作成
        for i in range(hash_table_size):
            box = Rectangle(width=1.2, height=0.6)
            index_text = Text(f"[{i}]", font_size=16, color=GRAY)
            index_text.next_to(box, LEFT)
            
            # この位置にデータがあるか確認
            stored_value = None
            for val in data:
                if val % hash_table_size == i:
                    stored_value = val
                    break
            
            if stored_value is not None:
                value_text = Text(str(stored_value), font_size=20)
                value_text.move_to(box.get_center())
                element = VGroup(index_text, box, value_text)
            else:
                empty_text = Text("−", font_size=20, color=GRAY)
                empty_text.move_to(box.get_center())
                element = VGroup(index_text, box, empty_text)
            
            if i < 5:
                element.shift(LEFT * 2 + UP * (2 - i * 0.8))
            else:
                element.shift(RIGHT * 2 + UP * (2 - (i-5) * 0.8))
            
            hash_boxes.append(element)
            hash_table.add(element)
        
        self.play(Create(hash_table))
        self.wait(0.5)
        
        # ハッシュ関数の説明
        hash_func_text = Text(f"hash({search_value}) % {hash_table_size} = {search_value % hash_table_size}", 
                            font_size=28, color=YELLOW)
        hash_func_text.shift(DOWN * 1.5)
        self.play(Write(hash_func_text))
        
        # 検索カウンター
        counter_text = Text("比較回数: ", font_size=24)
        counter_num = Text("0", font_size=24, color=ORANGE)
        counter = VGroup(counter_text, counter_num).arrange(RIGHT)
        counter.shift(DOWN * 2.5)
        self.play(Write(counter))
        
        # ハッシュ値を計算して直接アクセス
        hash_index = search_value % hash_table_size
        
        # 矢印でハッシュ位置を指す
        arrow = Arrow(
            start=hash_func_text.get_center() + UP * 0.3,
            end=hash_boxes[hash_index][1].get_center(),
            color=YELLOW,
            stroke_width=6
        )
        self.play(Create(arrow))
        
        # 1回の比較でチェック
        self.play(
            hash_boxes[hash_index][1].animate.set_fill(YELLOW, opacity=0.3),
            counter_num.animate.become(
                Text("1", font_size=24, color=ORANGE).next_to(counter_text, RIGHT)
            ),
            run_time=0.5
        )
        
        # 値が見つかった
        self.play(
            hash_boxes[hash_index][1].animate.set_fill(GREEN, opacity=0.5),
            hash_boxes[hash_index][2].animate.set_color(GREEN),
            run_time=0.5
        )
        
        found_text = Text("一発で見つかった！", font_size=32, color=GREEN)
        found_text.shift(DOWN * 0.5)
        self.play(Write(found_text))
        
        # 結果表示
        result_text = Text(
            f"要素数: {len(data)}  比較回数: 1 (O(1))",
            font_size=28,
            color=WHITE
        )
        result_text.shift(DOWN * 3.5)
        self.play(Write(result_text))
        self.wait(2)
    
    def show_performance_comparison(self):
        # 比較グラフのタイトル
        title = Text("検索性能の比較", font_size=42)
        title.to_edge(UP)
        self.play(Write(title))
        
        # グラフの軸
        axes = Axes(
            x_range=[0, 100, 20],
            y_range=[0, 100, 20],
            x_length=8,
            y_length=5,
            axis_config={"color": BLUE},
            x_axis_config={"numbers_to_include": [20, 40, 60, 80, 100]},
            y_axis_config={"numbers_to_include": [20, 40, 60, 80, 100]},
        )
        
        x_label = Text("要素数", font_size=24)
        x_label.next_to(axes.x_axis, DOWN)
        y_label = Text("比較回数", font_size=24)
        y_label.next_to(axes.y_axis, LEFT).rotate(PI/2)
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        
        # List の線形探索グラフ (O(n))
        list_graph = axes.plot(
            lambda x: x,
            x_range=[0, 100],
            color=RED
        )
        list_label = Text("List: O(n)", font_size=20, color=RED)
        list_label.next_to(list_graph, UR, buff=0.1)
        
        # Set のハッシュ探索グラフ (O(1))
        set_graph = axes.plot(
            lambda x: 1,
            x_range=[0, 100],
            color=GREEN
        )
        set_label = Text("Set: O(1)", font_size=20, color=GREEN)
        set_label.next_to(set_graph, RIGHT, buff=0.5)
        
        self.play(
            Create(list_graph),
            Write(list_label),
            Create(set_graph),
            Write(set_label)
        )
        
        # パフォーマンスの違いを強調
        diff_arrow = DoubleArrow(
            start=axes.c2p(80, 1),
            end=axes.c2p(80, 80),
            color=YELLOW,
            stroke_width=6
        )
        
        diff_text = Text("差が広がる！", font_size=24, color=YELLOW)
        diff_text.next_to(diff_arrow, RIGHT)
        
        self.play(Create(diff_arrow), Write(diff_text))
        
        # まとめ
        summary = VGroup(
            Text("List: 全要素を順番にチェック", font_size=22, color=RED),
            Text("Set: ハッシュで即座にアクセス", font_size=22, color=GREEN),
            Text("大量データではSetが圧倒的に高速！", font_size=24, color=YELLOW)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        summary.shift(DOWN * 2.5)
        
        self.play(Write(summary))
        self.wait(3)

# コマンドラインから実行する場合
if __name__ == "__main__":
    # 高品質レンダリング
    # manim -pqh list_vs_set_search.py ListVsSetSearch
    
    # プレビュー品質（開発時）
    # manim -pql list_vs_set_search.py ListVsSetSearch
    
    pass
