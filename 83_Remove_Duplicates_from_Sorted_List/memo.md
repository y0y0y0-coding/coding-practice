## まず自力で解く
- https://leetcode.com/problems/remove-duplicates-from-sorted-list/description/
- 長時間の電車移動が暇だったので、スマホで書いてみた。
- 方針は紙とペンを使わず頭の中のイメージのみで解いた
- 以前解いた、Sliding WindowやDPの問題のように、2人の人に探索してもらう方針を立てた
    - 先に進む人と後を追う人がいる。
    - 二人のいる場所の値が同じだったら
        - 先に進む人が次の場所へ進む
        - 後を追う人の次の場所を、その先に進む人の場所に書き換える
- 引数がNoneのとき、何もないときエラーが出た
    - 最初に`if head is None:`のケースを記載
- しかし、テストは通らなかった。

```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        pre = head
        if head is None:
            return head
        node = head.next

        while node:
            if pre.val == node.val:
                pre.next = node.next
            pre = node
            node = node.next

        return head
```

- `1 1 1` のように同じ値が3つ以上連続するときこの方法はだめ。
- わたしはそもそも同じ値が2つ連続するときしか想定できていなかった。
    - テスト通す前に気が付きたかった。
- `if pre.val == node.val:` ではなくて、`pre.val != node.val` を満たすまで更新する書き方にする。
- `while`を使ってみた。

```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        pre = head
        if head is None:
            return head
        node = head.next

        while node:
            while pre.val == node.val:
                node = node.next  
            pre.next = node

            pre = node
            node = node.next

        return head
```

- これでもエラーがでる。
- わかならかったので生成AIに相談。
    - `while pre.val == node.val` で`node`が`None`だったら駄目
    - またこのループ内の処理`node = node.next`で`node`が`None`になる可能性もある
- 修正し、以下のコードで通った。
- テストのたび、エラーを確認して局所修正して、なんとか通った形。
- この書き方はあまり筋が良くない気がするがどうなんだろうか。

```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        pre = head
        if head is None:
            return head
        node = head.next

        while node:
            while node is not None and pre.val == node.val:
                node = node.next

            pre.next = node

            if node is None:
                return head
            pre = node
            node = node.next

        return head
``` 

## 読みやすく整える
### 他の人の回答を読む：1人目
- https://github.com/olsen-blue/Arai60/pull/3
- 自分が書いたコードと比べるとすごいシンプル

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        while node is not None and node.next is not None:
            if node.val == node.next.val:
                node.next = node.next.next
                continue
            node = node.next
        return head
```

- わたしは登場人物二人に探索してもらうモデルを考えたが、これは一人で進むモデル
- この二人の役割は独立していないので、1人でこと足りる
    - `pre.next`は`pre`から一歩たどればOK
    - コードでは変数が増えるので、認知負荷が増えて筋が悪いかも。
- また、私のコードでは無理やり`while`を用いて書いていたけど、`continue`を使ってループを回すほうが書きやすいし、読みやすそう。
    - `continue`を「お預け」と表現しているのがわかりやすい


### 他の人の回答を読む：2人目
- https://github.com/SanakoMeine/leetcode/pull/4/changes
- 再帰で解く考え方
- 「責任者（番号が変わる前の最後の人）は君？違うなら責任者に行き着くまで伝言ゲームをして、責任者には僕に折り返す様に連絡しといて。あと責任者のアドレスリスト作りたいから、見つかった責任者にも同じ指示をするよう伝えといて」のイメージは面白い

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return None

        node = head
        while node.next is not None and node.val == node.next.val:
            node = node.next
        node.next = self.deleteDuplicates(node.next)

        return node
```

### 他の人の回答を読む：3人目
- https://github.com/skypenguins/coding-practice/pull/13/changes
- キー: ListNode.val、値: ListNode を要素にもつ辞書を作成する発想
- キーがすでに存在していたら、そのキーの値を書き換えればよい

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None:
            return head
        
        val_to_node = dict()
        node = head

        while node is not None:
            if node.val in val_to_node:
                val_to_node[node.val].next = node.next
                node = node.next
            else:
                val_to_node[node.val] = node
                node = node.next
        
        return list(val_to_node.values())[0]
```

- https://github.com/Kaichi-Irie/leetcode-python/pull/1 では`dict`ではなく`set`で記録をとっている


### 自分の回答を作成
- 一人の探索員が1ノードずつ前進していき、重複を見つけたらノードの接続を書き換えるほうが直感的で好み
- `dict`や`set`で状況を記録するのもありだが、記録しないですむならそれで良い。

```python
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        node = head
        while node is not None and node.next is not None:
            if node.val == node.next.val:
                node.next = node.next.next
                continue
            node = node.next

        return head
```

- 計算時間を考える
    - ループはノードの最大数とおなじ、合計で最大約300回
    - よって、計算時間は
        - 300 ÷ 10^7 = 0.00003 秒(30マイクロ秒)
        - 300 ÷ 10^6 = 0.0003 秒(300マイクロ秒)

## 時間を測って書き直す
- 全部消して、時間を測りながらもう一度書く。10分以内に一度もエラーを出さずに書けるようになるまで繰り返す。
- クリア
