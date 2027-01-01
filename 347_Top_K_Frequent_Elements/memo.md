## まず自力で解く
- 上位k個の要素を返す
- 長さkのheapqを作って、全要素を返すのが良さそう
    - arai60のHeapのカテゴリに入っているからというメタ読みをしてしまう。。良くないな。。
- 問題はどうやってheapqを作るか。
- 公式ドキュメント読んでみる 
    - https://docs.python.org/ja/3/library/heapq.html#basic-examples
- ヒープの要素はタプルにできる。これを使う。

```
h = []
heappush(h, (5, 'write code'))
heappush(h, (7, 'release product'))
heappush(h, (1, 'write spec'))
heappush(h, (3, 'create tests'))
heappop(h)
```
- 書いてみた

```python
import heapq


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        num_to_count = {}
        for num in nums:
            num_to_count[num] = num_to_count.get(num, 0) + 1

        top_kth_nums = []
        for num, count in num_to_count.items():
            if len(top_kth_nums) > k:
                heapq.heappushpop(top_kth_nums, (num, -count))
            heapq.heappush(top_kth_nums, (num, -count))

        result = []
        for _ in top_kth_nums:
            result.append(heapq.heappop(top_kth_nums)[0])

        return result
```

- `(num,-count)`より`(count,num)`のほうが良さそうなので書き換える
- heapq内の比較対象はタプルの第一要素にあってほしい

```python
import heapq


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        num_to_count = {}
        for num in nums:
            num_to_count[num] = num_to_count.get(num, 0) + 1

        top_kth_nums = []
        for num, count in num_to_count.items():
            if len(top_kth_nums) > k:
                heapq.heappushpop(top_kth_nums, (-count, num))
            heapq.heappush(top_kth_nums, (-count, num))

        result = []
        for _ in top_kth_nums:
            result.append(heapq.heappop(top_kth_nums)[1])

        return result
```

- Wrong Answer

```
nums = [1,2]
k = 2
Output:[1]
Expected:[1,2]
```

- 色々間違っている。。
- まず、以下のやり方を組み合わせてしまっている
    - マイナスを付け最大ヒープとして使うやり方
    - 上位k個だけ残すやり方
        - マイナスは付けない
        - 長さがkを超えたら、最小をpopするので最小ヒープとして扱えばいい。
        - 条件もk以上のとき、pushpop
- ２つを組み合わせているため、多いものを捨てている
- また、ifのあとにelse がないので、heappushpopした周でも、続けてheappushを実行している
- 最後のループで、ループの中で同じリストからheappopしているので、回るたびにリストが短くなり、途中でループが終わる
    - 生成AIに挙動をきいた
        - Pythonは内部で「今、何番目を見ているか」という番号を持っていて、毎周その番号を1つ進めます。そして番号がその時点のリストの長さに達したら終わり
    - https://docs.python.org/ja/3/tutorial/controlflow.html#for-statements
    - `コレクションを反復処理しながらそのコレクションを変更するコードを正しく書くのは難しいことがあります。`
    - ` (C のように) 繰返しステップと停止条件を両方ともユーザが定義できるようにするのとは違い、Python の for 文は、任意のシーケンス型 (リストまたは文字列) にわたって反復を行います。`
- 修正して通った

```python
import heapq


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        num_to_count = {}
        for num in nums:
            num_to_count[num] = num_to_count.get(num, 0) + 1

        top_kth_nums = []
        for num, count in num_to_count.items():
            if len(top_kth_nums) >= k:
                heapq.heappushpop(top_kth_nums, (count, num))
            else:
                heapq.heappush(top_kth_nums, (count, num))

        result = []
        for _ in range(k):
            result.append(heapq.heappop(top_kth_nums)[1])

        return result
```

## 読みやすく整える
### 他の人のコードを読む
- https://github.com/tarinaihitori/leetcode/pull/9/changes#r1816996368
- 例外処理を考える

```
問題設定は必ず k 種類あることになっていますが、なかった場合にどうするかは考えておいてください。
特別な値を返すか、Exception を投げるか、短いものでも返すか、プログラムを止めるか、そのあたりです。
```

- https://github.com/olsen-blue/Arai60/pull/9/changes#r1905335335
- `sorted`を使うと早い

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_frequency = defaultdict(int)
        for num in nums:
            num_frequency[num] += 1

        if len(num_frequency) < k:
            raise ValueError("Your input has fewer than k types of numbers.")
        
        nums_sorted_by_frequency = sorted(num_frequency, key=num_frequency.get, reverse=True)
    #まず、第一引数の「num_frequency」は辞書型だが、デフォルトで「辞書のキー」をイテラブルとして扱う(これはfor文でも同様)ので、「辞書のキー」がソート対象になる。
    #「key=num_frequency.get」とソート関数を指定することで、キーに対応する値によりソートされる。
    #reverse=Trueで降順。
    #sortedはソート後のリスト（辞書のキーが要素）を返す。

        top_k_nums = nums_sorted_by_frequency[:k]
        return top_k_nums
```

- `sorted(iterable, /, *, key=None, reverse=False)`
    - keyにはiterable の各要素から比較キーを取り出すための1引数関数を指定
        - 今回はdictのvalueを取り出すので`get`
        - `get()`と`()`がつかないのは、関数そのものを渡すため
    - https://docs.python.org/ja/3/builtins/functions.html#sorted
    - ソートのテクニック：https://docs.python.org/ja/3/howto/sorting.html
- `sorted`のほうが速いとは？
    - `sorted`はCで書かれた処理を1回呼ぶ
    - ヒープはPythonのforループで要素ごとに`heappush`/`heappushpop`を呼ぶ。そのたびに`Python`の処理のオーバーヘッドがかかる
- https://github.com/tarinaihitori/leetcode/pull/9/changes#r1816996368
- バケットソートについて
    - 値の範囲ごとに「バケツ(入れ物)」を用意しておき、各要素を対応するバケツに放り込んでから、バケツを番号順に見ていくことで並べる方法
    - これならば、ヒープやソートのような比較がいらない。時間計算量は`O(n)`になる。
- ただし、バケットを用意する必要があるためメモリの無駄がおおい。

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for num in nums:
            if num not in num_to_count:
                num_to_count[num] = 0
            num_to_count[num] += 1

        bucket = [[] for _ in range(len(nums) + 1)]

        for num, freq in num_to_count.items():
            bucket[freq].append(num)

        result = []
        for i in range(len(bucket) - 1, 0, -1):
            if bucket[i]:
                result.extend(bucket[i])
            if len(result) >= k:
                return result[:k]
```

- https://github.com/thonda28/leetcode/blob/main/problems/medium/python3/347/top-k-frequent-elements.step3.py
- `MyMaxHeap`を実装している。
- 読みやすい。これを30分、40分程度で書けると良いらしい

```python
class MyMaxHeap:
    def __init__(self, items: List[T]):
        self.tree = []
        for item in items:
            self.push(item)

    def push(self, item: T):
        self.tree.append(item)
        last_index = len(self.tree) - 1
        self._sift_up()

    def _sift_up(self):
        child = len(self.tree) - 1
        while child:
            parent = (child - 1) // 2
            if self.tree[parent] >= self.tree[child]:
                break
            self.tree[parent], self.tree[child] = self.tree[child], self.tree[parent]
            child = parent

    def pop(self) -> T:
        top_item = self.tree[0]
        last_item = self.tree.pop()
        if self.tree:
            self.tree[0] = last_item
            self._sift_down()
        return top_item

    def _sift_down(self):
        parent = 0
        while 2 * parent + 1 < len(self.tree):
            child = 2 * parent + 1
            right_child = child + 1
            if right_child < len(self.tree) and self.tree[child] < self.tree[right_child]:
                child = right_child
            if self.tree[parent] >= self.tree[child]:
                break
            self.tree[parent], self.tree[child] = self.tree[child], self.tree[parent]
            parent = child
```

- https://github.com/kazuki-official/leetcode/pull/9/changes
- `collections.Counterには標準で上位n件を表示するメソッドがある`
- https://docs.python.org/ja/3/library/collections.html#collections.Counter
    - dictのサブクラス
- Quick Selectについて
    - https://discord.com/channels/1084280443945353267/1183683738635346001/1185972070165782688
    - クイックソートを途中までやるというアルゴリズム
    - 生成AIに解説してもらった

```
クイックソートは、次の手順で並べる方法です。

基準にする値を1つ選ぶ(ピボット)
残りを「ピボットより小さいグループ」と「大きいグループ」に分ける
それぞれのグループを、同じやり方で並べる(再帰)

例:[5, 3, 8, 1, 2, 7]、ピボットを 5 にする

小さいグループ [3, 1, 2]、大きいグループ [8, 7]
それぞれを並べると [1, 2, 3] と [7, 8]
つなげて [1, 2, 3, 5, 7, 8]

クイックセレクトは、全部を並べるのではなく、「k 番目の値」だけを見つけたいときの方法です。手順2でグループに分けたあと、k 番目が入っている方のグループだけを調べ、もう片方は捨てます。

例:同じ配列で「小さい方から2番目」を探す

ピボット 5 で分けると、小さいグループ [3, 1, 2] には3個あるので、2番目はこの中にある → 大きいグループ [8, 7] は調べない
[3, 1, 2] の中で、また同じように分けて探す

片方のグループを毎回捨てるので、平均すると調べる量が n + n/2 + n/4 + … ≈ 2n になり、平均 O(n) です。ただし、ピボットの選び方が悪いと(毎回一番端の値を選ぶなど)、最悪 O(n^2) になります。

この問題では、出現回数で「上位 k 個と、それ以外」の境目を見つけるのに使います。
```

- 同率 k 位があるようなケースに対応している？？
    - https://github.com/potrue/leetcode/pull/9#discussion_r2083373858
    - https://github.com/potrue/leetcode/pull/9#discussion_r2083755650

```
実際の仕事のときを少し想像して欲しいんですね。

あなたは、配属されたチームでとりあえずセットアップができた。テックリードはめちゃくちゃ忙しそうです。
ウェブページになんかの上位 K 件を表示する機能をつけたいが、テックリードがやると別に書くのはすぐだがレビューアーとやりとりをしてプロダクションに持っていってとすると大変だ。

代わりに引き取ってあげたい。みたいなのが状況です。

同率になることはいまのところありえない。としても、事情が変わるかもしれないので、同率 K 位がたくさんあると全部出ますは避けたほうが良いように思いますね。
```


### 自分の回答を作る
- 例外処理を追加
- heapqを用意するのもいいが、`sorted`で並び替えるのがシンプルでわかりやすいので採用


```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        num_to_count = {}
        for num in nums:
            num_to_count[num] = num_to_count.get(num, 0) + 1

        if len(num_to_count) < k:
            raise ValueError("nums has fewer than k distinct values")

        nums_sorted_by_count = sorted(num_to_count, key=num_to_count.get, reverse=True)

        return top_kth_nums_sorted[:k]
```

- 計算時間を見積もる
- `sorted`の計算量は？
    - https://docs.python.org/3/builtins/time-complexity.html
    - O(n log n)
- nは最大で10^5
- 数の種類の最大は全部独立していた場合、10^5
- ステップ数は
    - 辞書を作る:約 10^5
    - sorted:10^5 × log₂(10^5) ≈ 10^5 × 17 ≈ 1.7 × 10^6
    - 合計:約 1.8 × 10^6
- 計算時間は、1.8 × 10^6 ÷ (10^6 〜 10^7) ≈ 約 0.18 〜 1.8 秒
- ただ、sortedの中の処理はCで動くので、Python の1ステップより速いため、上記の時間より短くなる想定

## 時間を測って書き直す
- 全部消して、時間を測りながらもう一度書く。
- 10分以内に一度もエラーを出さずに書けるようになるまで繰り返す。3回連続成功したら3段階目クリア
- クリア
