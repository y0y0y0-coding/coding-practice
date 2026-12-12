## まず自力で解く
- 以下のイメージで書いてみた
    - rightさん、leftさんが左端にいる
    - rightさんは左端から右端まで歩き、看板に書いてる値をチェックする
        - 看板の値をメモに書く。
        - ただし、看板の値がすでにメモに書かれていたら、leftさんに次の看板まで歩いてもらう

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        max_length = 0

        visited_chars = set()

        for right in range(len(s)):

            if s[right] not in visited_chars:
                visited_chars.add(s[right])
            else:
                left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
```

- テストでエラーが生じた

```
s = "pwwkew"
Output:4
Expected:3
```
- 紙に書いてみて間違いに気がつく
    - right = 2,rightが２つ目のw
    - left=1,leftが1つめのw
    - つまり同じ文字列にいる。こういうときは、さらにleftに動いてもらう必要がある
        - `s[right] != s[left]` または `right == left` になるまでleftを進める

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        max_length = 0

        visited_chars = set()

        for right in range(len(s)):

            if s[right] not in visited_chars:
                visited_chars.add(s[right])
            else:
                left += 1
                while s[right] == s[left] and right != left:
                    left += 1

            max_length = max(max_length, right - left + 1)

        return max_length
```

- `s = "pwwkew"`のときはpassしたが、`"!S``PW"`のときfailした。
- ここで諦めて生成AIに相談


```
ずれているのは、visited_chars が何を表しているかです。

このコードの visited_chars は「今までに一度でも見た文字」になっていますが、本来必要なのは「今の窓(left 〜 right)の中にある文字」です。left を進めて窓から外れた文字も、セットに残ったままなので、窓の外にある文字まで「重複」と判定されてしまいます。
```

- leftを1つ進めるたびに、`s[left]`をセットから除く必要がある
- 「s[right] がセットの中にある間」、それを繰り返す
- 重複がなくなったら、s[right] をセットに入れる

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        max_length = 0

        visited_chars = set()

        for right in range(len(s)):
            while s[right] in visited_chars:
                visited_chars.remove(s[left])
                left += 1

            visited_chars.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length
```

## 読みやすく整える
### 他の人PRを読む
#### 1人目
- https://github.com/olsen-blue/Arai60/pull/49#discussion_r2005295464
- 文字の記録を`sets`ではなく、`dict`でやっている。
    - 変数名からkeyとvalueになにが入るか推測できるのが、すごくいい
- rightが進んて見つけた文字列がメモに記録されていたら？
    - leftは、過去に見つけたその文字列より一つさきにワープできる
    - なぜ`max`で`left`と比較している？？
    - `left = seen_char_to_index[s[right]] + 1`では駄目？
    - ここで詰まる。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_char_to_index = {}
        max_length = 0
        left = 0
        for right in range(len(s)):
            if s[right] in seen_char_to_index:
                left = max(left, seen_char_to_index[s[right]] + 1)
            max_length = max(max_length, right - left + 1)
            seen_char_to_index[s[right]] = right
        return max_length
```

- `abba`のような場合、leftが左に戻ってしまうのを防ぐため。
- 言われれば納得するが、これに気がつける自信がない

```
left = seen_char_to_index[s[right]] + 1 だと、"abba"のような場合に、left ポインタが後退（左に戻る）してしまう。

    left ポインタが後退するのって、Windowの範囲 [left, right] の範囲の外、すでに探索したところに left が飛んでいっちゃうということなのか。(これは、いけない(某首相風)。)
    left = max(left, seen_index + 1) とすることが必要。 leftは左に戻さない。
```

- この方の別の解法をみる
- if文の条件を追加している
    - たしかにこれなら先ほどのような後退を防げる

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen_char_to_index = {}
        max_length = 0
        left = 0
        for right in range(len(s)):
            if s[right] in seen_char_to_index and left <= seen_char_to_index[s[right]]:
                left = seen_char_to_index[s[right]] + 1
            max_length = max(max_length, right - left + 1)
            seen_char_to_index[s[right]] = right
        return max_length
```

- 別の解法
    - set(s[begin:end]) で部分文字列の文字を集合にする
    - 面白いやりかた。

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        for begin in range(len(s)):
            for end in range(begin + 1, len(s) + 1):
                if len(set(s[begin:end])) == end - begin:
                    max_length = max(max_length, end - begin)
        return max_length
```

- `if s[right] in seen_char_to_index:`を書かなくても良くなる`dict.get()`の使い方

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        last_char_to_index = {}
        max_length = 0
        for right in range(len(s)):
            left = max(left, last_char_to_index.get(s[right], -1) + 1)
            max_length = max(max_length, right - left + 1)
            last_char_to_index[s[right]] = right
        return max_length
```

#### 2人目
- https://github.com/skypenguins/coding-practice/pull/3

```
頭の中のシミュレーターの精度を上げましょう。それと、「人が手でやるとしたらどうするか」と「複数人でシフトを組んでやってもらうとしたらどうするか」を考えてみるといいかと思います。
```

- 考え方は同じだった。
- `seen_char_set = set()` とあるが、変数名にメソッド名をいれるかは悩ましい。

#### 3人目
- https://github.com/mt2324/leetcode/pull/14/changes
- `defaultdict`
    - https://docs.python.org/ja/3/library/collections.html#collections.defaultdict
    - まだ無いキーを読もうとしたとき、エラーにせず、初期値を作って返す辞書
- `lambda`
    - https://docs.python.org/ja/3/tutorial/controlflow.html#lambda-expressions
    - 名前のない小さな関数を生成できます。例えば `lambda a, b: a+b`

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_to_last_index = defaultdict(lambda: -1)
        left = 0
        max_length = 0
        for right in range(len(s)):
            if left <= char_to_last_index[s[right]]:
                left = char_to_last_index[s[right]] + 1
            char_to_last_index[s[right]] = right
            max_length = max(max_length, right - left + 1)
        return max_length
```

- dictを使った書き方は幅がある

#### 自分のコードを整える
- 直感的にかけるのは、dictを使った書き方ではなく、setを使ったやり方。
- dictを使ったやり方は考えることが多い
    - まだ一度も出てきていない文字をどう扱うか？など
- setの変数名はvisitedというよりcheckedのほうがしっくりくるかな？
    - visitedは人が場所に訪れたかというニュアンス
    - 人が動いているようにみえるのは私の脳内イメージの話

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        max_length = 0

        checked_chars = set()

        for right in range(len(s)):
            while s[right] in checked_chars:
                checked_chars.remove(s[left])
                left += 1

            checked_chars.add(s[right])
            max_length = max(max_length, right - left + 1)

        return max_length
```

- 計算時間を見積もる
- `0 <= s.length <= 10^5`
- ステップ数は最大 2 * 10^5
    - whileのループの合計は最大 n回
- 2 × 10^5 ÷ (10^6 〜 10^7) ≈ 約 0.02 〜 0.2 秒

## 時間を測って書き直す
- 3回連続成功


