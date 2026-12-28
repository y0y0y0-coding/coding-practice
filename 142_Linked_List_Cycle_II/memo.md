## まず自力で解く
- https://leetcode.com/problems/linked-list-cycle-ii/description/
- 最初のノードから進んでいき、同じノードに2回ついたらループがある
- 探索記録は`set`で表現すれば良い
- `141. Linked List Cycle`とやること同じ
    - https://leetcode.com/problems/linked-list-cycle/description/

```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        visited_nodes = set()
        node = head

        while node:
            if node in visited_nodes:
                return node

            visited_nodes.add(node)
            node = node.next

        return None
```


## 読みやすく整える
### 他の人のコードを読む：1人目
- https://github.com/olsen-blue/Arai60/pull/2/changes
- `ptr`はなんの略だろう？基本的に方針は同じだった
    - https://github.com/olsen-blue/Arai60/pull/2#discussion_r1899084826
    - pointerだった

### 他の人のコードを読む：2人目
- https://github.com/kazuki-official/leetcode/pull/2/changes
- 方針は同じ。
- `seen = set()`  という命名は、個人のもつイメージの違いを反映していておもしろい。

### 自分の回答を整える
- 他の人のPRもみたが、基本的に同じ解法であった
- 自分の最終的な解法も最初ので良しとした

```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        visited_nodes = set()
        node = head

        while node:
            if node in visited_nodes:
                return node

            visited_nodes.add(node)
            node = node.next

        return None
```

- 計算量を見積もる
- 全ノードを探索した場合、全ノードの数がステップ数になる。最大10^4ステップ
- 実行時間は、
    - 10^4 ÷ 10^7 = 0.001 秒(1ミリ秒)
    - 10^4 ÷ 10^6 = 0.01 秒(10ミリ秒)

## 時間を測って書き直す
- スムーズに回答できたのでスキップする

