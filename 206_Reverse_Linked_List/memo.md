## まず自力で解く
- nodeをheadから一つずつ探索して、以下の操作をすればよい
    - 連結先のノードを前にいたノードに変更する
- そのためには、
    - 次のノードに進む前に、現在いるノードをメモする
        - 次のノードに進んだとき、連結先の変更に必要
    - 連結先のノードを書き換えたら、次に進むノードの情報が上書きされるので、連結先を書き換える前にメモする
    
```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        privious_node = None
        node = head

        while node is not None:

            next_node = node.next
            node.next = privious_node

            privious_node = node
            node = next_node

        return head
```

- エラー
- 書き換えたLinked Listの先頭が`head`でないことに気がつく。
- 書き換え後のLinked Listの先頭は`previous_node`だった。
    - スペルミスも直した

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        previous_node = None
        node = head

        while node is not None:

            next_node = node.next
            node.next = previous_node

            previous_node = node
            node = next_node

        return previous_node
```

- 通った。

## 読みやすく整える
### 他の人のコードを読む
- https://github.com/olsen-blue/Arai60/pull/7/changes
- 変数について
    - https://github.com/tarinaihitori/leetcode/pull/6/changes/7ae6c941f485e4fd52fab64cf17584150ea87d03#r1811921288

```
previous, current は、「作業中に私が注目していたやつとその前に注目していたやつ」ということですが、それは人には伝わりませんね。
```

- どうやら修正が必要な感覚のズレがある
- 私は「コードを書く人の目線」で変数を命名している
- エンジニアリングを考えると、「(初めて)コードを見る人」の視点で命名する必要がある
    - 処理を追っている人の視点ではなく、変数が何を表しているかを含んでいない
- この方は、`notFixed`や`lastFixed`としている
- 同じコメントをしている方がいたが、`fix`が個人的に違和感あった。
    - 変数の状態は表されているので、好みの問題

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        lastFixed_node = None

        while node:
            notFixed_node = node.next
            node.next = lastFixed_node
            lastFixed_node = node
            node = notFixed_node    

        return lastFixed_node
```

- https://github.com/t0hsumi/leetcode/pull/7#discussion_r1875385145

```
仕事をループの途中で引き継いだとしましょう。

これが node と previous ね、という書き置きがあったら何言っているんだって感じじゃないですか。

先頭からひっくり返していって「まだひっくり返していない部分」と「もうひっくり返した部分」という引き継ぎになるでしょう。

node は、まだ一番注目しているくらいの意味でいいでしょうが、previous は、意味ではなくて操作の順番から付いている名前ですね。 意味と形式のどちらから名前を付けるかは状況次第で、なるべくパズルを作らないようにつけましょう。
```

- 意味ではなく操作の順番で命名している。意味と形式で名前を付けるｋは状況次第。
- 引き続き他の人の解法を読む
- https://github.com/t0hsumi/leetcode/pull/7/changes
- スタックを使った解法
    - すんなり読めた。
    - `dummy_head`を作成するのはテクニックっぽい

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack = []
        node = head
        while node is not None:
            stack.append(node)
            node = node.next
        
        dummy_head = ListNode()
        tail = dummy_head
        while stack:
            tail.next = stack.pop()
            tail = tail.next
        tail.next = None
        return dummy_head.next
```

- 後ろから作るという発想がおもしろかった

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse_list_helper(
            head: Optional[ListNode]
        ) -> Tuple[Optional[ListNode], Optional[ListNode]]:
            if head is None:
                return None, None
            if head.next is None:
                return head, head
            tail_list = head.next
            head_node = head
            head_node.next = None
            
            reversed_head, reversed_tail = reverse_list_helper(tail_list)
            reversed_tail.next = head_node
            reversed_tail = reversed_tail.next
            return reversed_head, reversed_tail
        return reverse_list_helper(head)[0]
```

- 先頭から付け替える場合
- `tail_list`という変数の`list`が何を意味するかがわからなかった。

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse_list_helper(
            head: Optional[ListNode],
            reversed_head: Optional[ListNode]
        ) -> Optional[ListNode]:
            if head is None:
                return reversed_head
            tail_list = head.next
            head.next = reversed_head
            reversed_head = head
            return reverse_list_helper(tail_list, reversed_head)
        return reverse_list_helper(head, None)
```

- Linkを全部バラす(`None`にする)という発想も面白い

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        stack = []
        while node is not None:
            next_node = node.next
            node.next = None
            stack.append(node)
            node = next_node

        dummy_head = ListNode()
        node = dummy_head
        while stack:
            node.next = stack.pop()
            node = node.next
        return dummy_head.next
```

### 自分のコードを整える
- スタックにノードを全部格納する方法や再帰処理の方法もあるが、先頭から一つずつ確認する最初の方法が直感的で好ましいと感じた
- 問題はコード内の変数
- 他人が読む場合、操作でなく意味がわかるようにする
- `previous_node` → `reversed_head`にした
- `next_node`を`remaining_head`にするか迷ったが、`next`が`node`との関係を表しているため問題ないと判断した。

```python
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        reversed_head = None
        node = head

        while node is not None:

            next_node = node.next
            node.next = reversed_head

            reversed_head = node
            node = next_node

        return reversed_head
```

- 計算時間の見積もり
    - 最大ステップ数はノードの最大数5000なので、
        - 5000 ÷ 10^7 = 0.0005 秒(0.5ミリ秒)
        - 5000 ÷ 10^6 = 0.005 秒(5ミリ秒)


## 時間を測って書き直す
- 全部消して、時間を測りながらもう一度書く。10分以内に一度もエラーを出さずに書けるようになるまで繰り返す。
- クリア。
- コードを書く練習というより、操作ではなく他者が意味を汲み取れるような変数の付け方の意識付けの練習みたいだった