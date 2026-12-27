## まず自力で解く
- Permutations 順列という意味
- 手作業で考えて、再帰的にできないかを考えた
- 例えば`[1,2,3,4]`の場合
    - `permute([2,3,4])` の各配列の末尾に`1`を付与
    - `permute([1,3,4])` の各配列の末尾に`2`を付与
    - `permute([1,2,4])` の各配列の末尾に`3`を付与
    - `permute([1,2,3])` の各配列の末尾に`4`を付与
- コードでの表現のしかたがわからず断念。
- 以下は途中まで書いたもの

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []

        for i in range(len(nums)):
            temp_nums = nums
            temp_nums.pop(i)
            self.permute(temp_nums)
```

- 15分たったので回答を見る

## 読みやすく整える
### 他の人にコードを読む：1人目
- https://github.com/olsen-blue/Arai60/pull/51

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        all_permutations = []
        permutation = []
        def generate_permutaions(remain_nums: List[int]):
            if len(permutation) == len(nums):
                all_permutations.append(permutation.copy())
                return
            for index, remain_num in enumerate(remain_nums):
                permutation.append(remain_num)
                generate_permutaions(remain_nums[:index] + remain_nums[index + 1:])
                permutation.pop()
        generate_permutaions(nums)
        return all_permutations
```

- 樹形図を上からたどり、根についたら記録するイメージ
- バックトラック(バックトラッキング)と呼ばれる手法
    - 「1つ選んで先へ進み、行き止まり(または一番下)まで行ったら1段戻って、別の選択肢を試す」というやり方
- 人間は紙に樹形図を書くとき、各段ごとに書くことができるが、コンピュータでそれを表すのが難しいのかな？
- コンピュータは最後まで突き進む必要がある。
- なんとなくはわかるが、読めているか自信がない
    - 頭の中で再帰後の処理があいまい
- 自分の回答とするかはともかく、10分以内に3回連続で書けるようになるまで練習した
- 
- イマイチしっくりこないが進める 


- スタックの解法を読み解く

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        all_permutaions = []
        stack = [([], nums)]
        while stack:
            permutaion, rest_nums = stack.pop()
            if len(permutaion) == len(nums):
                all_permutaions.append(permutaion)
                continue
            for index, rest_num in enumerate(rest_nums):
                next_permutaion = permutaion + [rest_num]
                next_rest_nums = rest_nums[:index] + rest_nums[index + 1:]
                stack.append((next_permutaion, next_rest_nums))
        return all_permutaions
```
- さきほどの回答は、permutaionのリストをappend,popするタイミングがなかなか掴めなかったが、スタックに作成途中のpermutaionと利用していない数を用意する。こちらの回答のほうが直感的に理解しやすく好み。
- ただし、メモリは多く使う。

- スタックと再帰のイメージ

```
再帰をスタックに直すときにどうするかというので、箱に「これからしなきゃいけない内容の書かれた紙」を入れていって箱が空になったら終わりという説明をしたことがあります。
```

### 他の人にコードを読む：2人目
- https://github.com/skypenguins/coding-practice/pull/31/changes
- `permute_helper`という命名が面白くてわかりやすいと思った
- ただ、`path`という表現がしっくりこなかった。おそらく樹形図のイメージからきている。
- BFSでも書ける
- 「人間は紙に樹形図を書くとき、各段ごとに書くことができるが、コンピュータでそれを表すのが難しいのかな？」と思ったが、そんなことなかった。

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        queue = deque()
        queue.append((nums, []))

        while queue:
            nums, path = queue.popleft()
            if not nums:
                result.append(path)
            
            for i in range(len(nums)):
                new_nums = nums[:i] + nums[i+1:]
                queue.append((new_nums, path + [nums[i]]))
            
        return result
```

### 自分の回答を作成
- 直感的に書けるのはBFSかDFS。

```python
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        all_permutaions = []
        partial_permutations = [([], nums)]

        while partial_permutations:
            permutaion, rest_nums = partial_permutations.pop()

            if not rest_nums:
                all_permutaions.append(permutaion)

            for index, num in enumerate(rest_nums):
                partial_permutations.append(
                    (permutaion + [num], rest_nums[:index] + rest_nums[index + 1 :])
                )

        return all_permutaions
```

- BFS

```python
from collections import deque


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        all_permutaions = []
        partial_permutations = deque([([], nums)])

        while partial_permutations:
            permutaion, rest_nums = partial_permutations.popleft()
            if not rest_nums:
                all_permutaions.append(permutaion)

            for index, num in enumerate(rest_nums):
                partial_permutations.append(
                    (permutaion + [num], rest_nums[:index] + rest_nums[index + 1 :])
                )

        return all_permutaions
```

- メモリ使用量を考慮するとバックトラックが良いと思いますが、ひとつの変数を使い回すのが認知負荷が高かった。
- 樹形図を一段ずつ手が書く作業と一致するためBFSを自分の回答とします。

## 時間を測って書き直す
- 以下のBFSのコードを10分以内に一度もエラーを出さずに書けるようになるまで繰り返す。
- 3回連続成功したらクリアできた

```python
from collections import deque


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        all_permutaions = []
        partial_permutations = deque([([], nums)])

        while partial_permutations:
            permutaion, rest_nums = partial_permutations.popleft()
            if not rest_nums:
                all_permutaions.append(permutaion)

            for index, num in enumerate(rest_nums):
                partial_permutations.append(
                    (permutaion + [num], rest_nums[:index] + rest_nums[index + 1 :])
                )

        return all_permutaions
```

## 思考のメモ
- `46. Permutations` に関する話ではなく、学習に関する疑問や考え方で思い浮かんだことのメモです。
- 他人のコードをスムーズに読めなかったとき、「わからない」や「むずかしい」と反応してしまい、集中力が切れる
    - 一旦作業を中断してしまうこともある
- 他人のコードを理解するため、自分が経験していたロールモデルに無理やり落とし込もうとしている？
    - 書いた人の思考ではなく、それを自分のわかりやすい思考に当て嵌めようとしている？
    - 素直に書いた人の思考をそのまま、受け入れる必要がある？読むときは自分流のアレンジをしてはいけない？
        - 自分の思考の幅が広がらない気がする
- これまで10問程度進めたが、習得できているか不安を感じる
    - エンジニアリングできるという状態、四則演算と同じ精神状態に落とし込めている？
- 「読むこと」について
    - 日本語の文章を読むこと、ソースコードを読むことは本質的に同じ？
    - 書いた人の思考を、自分の中で実行すること？
    - 以前読んだ、「新釈現代文」や「習得への情熱」という本にも本質的には同じことが書かれていた気がする。読み返してみよう
        - https://pacademic.com/shinshakugendaibun-review/


