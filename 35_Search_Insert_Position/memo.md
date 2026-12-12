## まず自力で解く
- leftの初期値を0
- rightの初期値を配列の右端のindexとする
- leftとrightの中央値midを計算する
- nums[mid]がtargetの値だったら終了
- target < nums[mid] の場合、targetはmidより左にある
    - rightをmidに更新
- target > nums[mid]の場合、targetはleftより右にある
    - leftをmidに更新
- 上記を繰り返し、探索をしていく
- 終了条件はleft とrightが同じ値のとき
- 最初に書いたコード

```Python
class Solution:
    def searchInsert(self, nums:list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left != right:
            if nums[left] < target < nums[right]:
                return right

            mid = (left + right) // 2
            if target == nums[mid]:
                return mid
            if  target < nums[mid]:
                right = mid
            else:
                left = mid
    
```

- タイムアウトした。
- rightとleftの更新のしかたが間違っていそう。
    - right = mid + 1
    - left = mid - 1
- かわらずタイムアウト
- 生成AIに相談
- またイメージで考える
    - 表に数字が書かれたカードがあり、それらが裏返しで並べられている。
    - targetの書かれた数字をどこに置くか、調べるゲーム。ただし全部のカードをめくってはいけない
    - カードの上におく目印をふたつ用意する
        - leftの目印
        - rightの目印
    - まずleftの目印は、一番左のカードの上におく
    - rightの目印は一番右のカードの隣に置く
        - ここがつまずいた点。一番右のカートの隣は答えの候補になり得る
    - 次にmidを計算して、midの一にあるカードをめくる
        - カードの値がtargetより小さい場合
            - targetはmidより右における
            - ここもつまずいた。
            - midの位置は答えになりえない
            - そのため、left = mid + 1 に移動させる
        - カードの値がtargetより大きい場合
            - targetはmid**から**左における
            - midの位置にtargetをおける可能性がある
            - right = mid に移動できる
    - カードめくりを繰り返していく、いつおわるか？
        - leftとriggtの目印が同じ位置になるとき
            - この位置より左は全部targetより小さく、そこから右は全部大き
            - 返す値になる
- コードにすると以下

```Python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                right = mid
            else:
                left = mid + 1

        return left
```

## 読みやすく整える
- 二分探索の議論
    - https://discordapp.com/channels/1084280443945353267/1084283898617417748/1281949274367594507
- https://discordapp.com/channels/1084280443945353267/1084283898617417748/1282392271643345007

```
りあえず、いくつか切り分けるところがあると思っていて、解きたい問題が何種類かあるわけですよね。

たとえば、[1, 1, 3, 3, 5, 5] に対して 0, 2, 3, 4, 6 が来た時にそれぞれ何が返ってほしいのか、以下、以上、未満、より大きいどれなのか、インデックスなのか境界なのか、境界であるとしたら、境界の表現方法はどうなっているのか。(すべているかはともかく。)


ちなみになんですが、正直、はじめの分け方からして、気に食わないです。

「半開か閉か」という問いは、書き方の話、表現の分類の話ですよね。それ、読み書きしている人の興味とはずれている気がします。

書く方だったら「こういうことがしたい」「そのための方法はこれがある」「これを選ぶ」という順序で考えますよね。

読む方だったら「こう書かれている」「こう解釈できる」「そこに書かれていない方法では、この入力に対して違う出力が出るから、これが選ばれている」であり、

書き換える方だったら「こういう入力ではこうなるが、本当はこうしたいからこのときだけこうなるようにこうする」であると思います。

欲求と実行の分類の話をして欲しいんですが、見かけの話をしているように見えます。というわけで、「たとえば」と書きました。
```

- 欲求と実行による分類
    - 書く人だったら
        - こういうことがしたい
        - そのための方法はこれがある
        - これを選ぶ
- https://discordapp.com/channels/1084280443945353267/1084283898617417748/1282492138596204604

```
小田さんと同じようなことを別の表現で書いてみます。

rihib さんは、手段を最初に分類し、各手段がどのような目的を果たすことができるかを書いているように思います。これは rihib さんの思考がそのまま反映されているように思います。

ですが、本来は思考や行動の順番が逆のはずなのです。何をしたいかという目的が一番初めにあり、目的を達成するための数値目標を設定し、目標を達成するための手段を考え、手段を実行し、実行した結果を確認し、目標を達成できたかどうかを判断する、という流れが一般的だと思います。 rihib さんは、手段を最初に考え、その手段が何の目的のために使えるかを考えてしまっているように感じます。あるいは目的と手段の区別がついていないように感じられます。

まずは、自分が今考えている内容が目的と手段のどちらなのかを分類できるようになることをお勧めいたします。そして、はじめに目的を考えることをお勧めいたします。そして目的に応じて手段を考えられるようになるとよいと思います。 
もう一つ別の視点から書きます。この Discord サーバーの目的は、平均的なソフトウェアエンジニアから見て、違和感・忌避感を感じられないような人材になる事だと思います。 rihib さんの現在の思考パターンは、小田さんの「気に食わない」という表現にもあるように、平均的なソフトウェアエンジニアから見て忌避感が強いものだと思います。この思考パターンが改善されることを願います。
```
- 思考の流れ。この問題に限らず一般的なこと。
    - はじめに目的を考える
    - 目的に応じた手段を考える
- 私は今回このような思考でコードをかけた？？

### 他の人のコードを読む
#### 1人目
- https://github.com/skypenguins/coding-practice/pull/12

```Python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        
        return left
```

- 自分の書いたコードとの違いは、`target==nums[mid]` がないこと
    - この場合は、targetと同じ値をめくったらright = midになり、あとはleftがその位置にくる

- https://github.com/skypenguins/coding-practice/pull/12/changes#r2204582993

```
少し前の自分の理解はこれでした。いまは、ここに挙げた分類の軸の他に、 left と right が値の位置を表す場合と、値と値の間の境界の位置を表す場合という分類もあると思っています。下のコードは、以下の 2 つの解釈ができます。

    left と right は値の位置を表している。区間には値が 1 個以上含まれている。区間には、 target 以上の最小の値が常に含まれている。 left は区間の左端の要素の位置を表している。 right は区間の右端の要素の 1 つ右の要素の位置を表している。
    left と right は値と値の境界の位置を表している。区間には境界が 1 個以上含まれている。境界が 1 個に定まったとき、境界の左側には target 未満の値のみが、境界の右側には target 以上の値のみがそれぞれ含まれる。 left は区間の左端の境界の位置を表している。 right は区間の右側の境界の位置を表している。

ソースコードとの整合性が取れるような解釈、読み方ができればよいと思います。
```
- leftとrightを境界と解釈することもできる。

#### 2人目
- https://github.com/kazuki-official/leetcode/pull/41/changes
- `mid = begin + (end - begin) // 2` の解釈に苦戦
    - `(begin + end) // 2` と同じ値になる
    - C++ や Java のように整数に上限がある言語では、begin + end が大きすぎて上限を超える(あふれる)ことがあるらしい

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if not nums:
            return 0

        begin = 0
        end = len(nums)
        while begin < end:
            mid = begin + (end - begin) // 2
            
            if nums[mid] == target:
                return mid
            
            if nums[mid] < target:
                begin = mid + 1
            else:
                end = mid

        return end
```

- 他にもいくつか読んだが、同じようなコードだったため、割愛

### 区間の用語
- 他の人にPRにでてきたので、まとめておく。
- ただし、この分類で問題を解かない。

| 用語 | 書き方 | 意味 | 例(a=2, b=5) |
|---|---|---|---|
| 閉区間 | `[a, b]` | 両端を含む | 2, 3, 4, 5 |
| 開区間 | `(a, b)` | 両端を含まない | 3, 4 |
| 半開区間 | `[a, b)` | 左端は含み、右端は含まない | 2, 3, 4 |
| 半開区間 | `(a, b]` | 左端は含まず、右端は含む | 3, 4, 5 |

- `[` `]` は「含む」、`(` `)` は「含まない」

### 整えたコード

```Python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                right = mid
            else:
                left = mid + 1

        return left
```

- 計算時間の見積もり
    - `1 <= nums.length <= 10^4`
    - O(log n)　なので、log₂(10^4) ≈ 13.3 約 14 ステップ
    - 14 ÷ (10^6 〜 10^7) ≈ 約 1.4 〜 14 マイクロ秒


## 時間を測って書き直す
- 失敗。混乱中。
- `target < nums[mid]` なので、targetが挿入できる候補はmidより左にある。
    - 最初かいたときは、targetが**ない**区間を考えていたら、こんがらがってしまった。
    - `target <`なので、素直に`target`がありえる位置はmidより左
    - ただし、midの位置はまだ`target`の候補か？を考える必要がある
        - ありえる。
        - なので、`right = mid`
- `target > nums[mid]` の場合
    - `target`がある位置を考える(ない位置で考えない)
        - midより左
        - midの位置は含む？
    

```python
class Solution:
    def searchInsert(self,nums:list[int], target:int) -> int:
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2

            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                left = mid + 1
            else:
                right = mid

        return left
```

- 日を改めて書きなおし
- 3回連続でかけた

```python
        left = 0
        right = len(nums)

        while left < right:
            mid = (left + right) // 2
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                right = mid
            else:
                left = mid + 1

        return left 
```

### コードを書きながら考えていること

表に数字が書かれたカードが、伏せられて並んでいる。数字は左から昇順に並んでいる。
target のカードを、昇順が崩れないように置くには、どの仕切りの位置に置けばよいかを調べる。

1. left の仕切りを一番左のカードの左、right の仕切りを一番右のカードの右に置く。
   target は全部のカードより左や右に置かれることもあるため。
2. left と right の中間 mid を計算し、mid のカードをめくって target と比べる。
3. target < nums[mid] のとき、target は mid のカードより左に置ける。
   なので仕切り mid はまだ答えの候補。right を mid に置く。
4. target > nums[mid] のとき、target は mid のカードより右に置ける。
   なので仕切り mid は答えの候補にならず、mid + 1 が候補になる。left を mid + 1 に置く。
5. 2〜4 を、left と right の仕切りが重なるまで繰り返す。
   重なった仕切りの位置が、target を置く場所。
6. カードが1枚になったとき(right = left + 1)、mid = left になる。
   right = mid でも left = mid + 1 でも、2つの仕切りは重なる。
   なので無限ループにはならず、while の条件は left < right で問題ない。
