## まず自力で解く
- 単純に考えて
    - n > 0 なら、xをn回掛ける
    - n ==0 なら、1
    - n < 0 なら、1をxでn回割る
- そのまま書いてみる
- タイムオーバーした

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        result = 1

        if n > 0:
            for i in range(0, n):
                result = result * x
        elif n == 0:
            return 1
        else:
            for i in range(0, -n):
                result = result / x


        return result
```

- 3の10乗を計算するのに、3を10回掛け算しないなーと思った
- 3^10 = 9 ^ 5 = 81 ^ 2 * 9 
- ここに工夫の余地がありそう
    - Pow(3,10) = Pow(3*3,10//2) = Pow(9,5)
        - nが偶数ならシンプル
    - Pow(9,5) = Pow(9*9,5//2) * 9
        - nが奇数ならPowだけで表せない
    - Pow(81,2) = Pow(81*81, 2//2) = Pow(81*81,1)
    - Pow(81*81,1) = Pow(81*81, 1//2) * 81*81
    - Pow(81*81,0) = 1
- 再帰でいけそう
- n < 0の割り算の場合は？
    - 3 ^ -10
    - Pow(3,-10) = 1 / Pow(3,10)
    - Pow(3,10)を計算するので同じことをやっている
- あらためて書き直す
- 再帰は呼び出し回数に上限があるので、あまり使いたくないなーと思いつつ、他に思いつかなかったので書く

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        result = 1
        if n > 0:
            if n % 2 == 0:
                result = self.myPow(x * x, n // 2)
            else:
                result = self.myPow(x * x, n // 2) * x
        elif n == 0:
            return 1
        else:
            return 1 / self.myPow(x, -n)

        return result

```

- `self.myPow`の`self`を毎回書き忘れる。理屈を掴めていない。

```
Python は「関数の中 → ファイルの一番外側 → 組み込み」の順に探します。メソッドはこのどこにもなく、インスタンスの中にあります。
なので、self. を付けて「このインスタンスの中を探して」と場所を教える必要があります。
```

- 計算時間の見積もり
- 毎回nを半分にしているので、計算量は`O(log n)`
- 制約は -2^31 <= n <= 2^31 - 1 なので、
    - ステップ数:log₂(2^31) = 約 31 回
    - 1 ÷ (10^6 〜 10^7) ≈ 約 3 〜 30 マイクロ秒
- 再帰を使いたくなかったと書いたが、この計算量とステップ数ならば問題ないと考えを改めた

## 読みやすく整える
まず、他の人のコードを読む。
Python以外も読んでみる。

### 他の人のコードを読む
#### 1人目
- https://github.com/colorbox/leetcode/pull/57/
- C++初めて読む
- https://github.com/colorbox/leetcode/pull/57/changes#r4355849458

```
コメントありがとうございます。
はい、ここはMIN_INT対策で+1と/xしています。
```
- `MIN_INT`とは？
```
C++ や Java の int は、扱える範囲が -2^31 〜 2^31 - 1(約 -21億 〜 +21億)と決まっています。マイナス側の方が1つだけ広いのがポイントです。

MIN_INT の問題
n が一番小さい値 -2^31(MIN_INT)のとき、-n は 2^31 になりますが、これはプラス側の上限 2^31 - 1 を1つ超えるので、int で表せません(あふれて、正しい値になりません)。

対策
先に n + 1 してから符号を反転すると、-(n + 1) = 2^31 - 1 で、ちょうど上限に収まります。

1つ少なくした分は、最後に / x でもう1回割って補っています。

1 / x^(2^31 - 1) / x  =  1 / x^(2^31)

なので、-n を直接計算せずに、同じ答えを出せます。

Python の整数には上限がないので、Python ではこの対策は不要です。
```
### 2人目
- https://github.com/rimokem/arai60/pull/45
- ビット演算を用いたループでの解答
- `remaining & 1`
    - `0....1`
- `remaining >>= 1` 
    - 右シフト
    - 右からはみ出した桁は消える
    - 10進数でいうと `//2`をやってい
- 考え方はnをビット表示し、右からみていく。1だったら、掛け算する。
    - 左から1つめの値が1だったら、x^1 を掛ける
    - 左から2つめの値が1だったら、x^2 を掛ける
    - 左から3つめの値が1だったら、x^4 を掛ける
    - 左から4つめの値が1だったら、x^8 を掛ける
    - を繰り返す。
- 初見では、なぜ`remaining // 2`ではなく、`remaining >>= 1`としているのかわからなかったが、ビットで考えているならこの表記がしっくりくる。
- PRに考え方が書いてあったため読み解けたが、書いていなかったら多分読めなかった。

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0
        base = x
        remaining = n
        while remaining > 0:
            if remaining & 1:
                result *= base

            base *= base
            remaining >>= 1

        return result
```

- 再帰を利用しない考え方

### 3人目
- https://github.com/kazuki-official/leetcode/pull/46
- 再帰処理をしない書き方。
    - x *= multiplier　で余分にかけるxをまとめて反映している
- xの意味がもとの引数から変化していくので読みづらさを感じた

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        if n < 0:
            x = 1 / x
            n *= -1

        multiplier = 1
        while n > 1:
            if n % 2 == 1:
                multiplier *= x
            x = x * x
            n = n // 2

        x *= multiplier

        return x
```

### 自分のコードを整える
- ビット演算の考え方も好みであるが、コード単体で読み解くことを考えると自分の書いた方法が好ましいと考えた。
- 考え方として、最初は以下の三パターンで場合わけをした。
    - `n>0`
    - `n=0`
    - `n<0`
- 他の人のコードでは`n<0`の場合を以下のようなコードで、`n>0`にまとめていることが多かった。

```Python
        if n < 0:
            x = 1 / x
            n *= -1
```
- この書き方だと、`1/x`が正確な値でないので、先に`x`をn回かけて、最後に`1/resule`するほうが正確と考えた
- また戻り値の型ヒントがfloatなので、`result=1.0` `return 1.0`と
- また、n==0 n<0の処理内でreturnしているので、同じようにする
- 下のようになった。読みやすいかと言われると悩ましい。。。。

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n > 0:
            if n % 2 == 0:
                return self.myPow(x * x, n // 2)
            else:
                return self.myPow(x * x, n // 2) * x
        elif n == 0:
            return 1.0
        else:
            return 1 / self.myPow(x, -n)
```

- 上記コードのxの二乗を`x*x`でなく、`x**2`としたらエラーがでた。

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n > 0:
            if n % 2 == 0:
                return self.myPow(x**2, n // 2)
            else:
                return self.myPow(x**2, n // 2) * x
        elif n == 0:
            return 1.0
        else:
            return 1 / self.myPow(x, -n)
```

- エラー内容

```bash
OverflowError: (34, 'Numerical result out of range')
                      ~^^~
    return self.myPow(x**2, n // 2) * x
Line 7 in myPow (Solution.py)
  [Previous line repeated 6 more times]
           ~~~~~~~~~~^^^^^^^^^^^^^^
    return self.myPow(x**2, n // 2)
Line 5 in myPow (Solution.py)
           ~~~~~~~~~~^^^^^^^^^^^^^^
    return self.myPow(x**2, n // 2)
Line 5 in myPow (Solution.py)
           ~~~~~~~~~~^^^^^^^^^^^^^^
    return self.myPow(x**2, n // 2)
Line 5 in myPow (Solution.py)
               ~~~~~~~~~~^^^^^^^
    return 1 / self.myPow(x, -n)
Line 11 in myPow (Solution.py)
    ret = Solution().myPow(param_1, param_2)
Line 41 in _driver (Solution.py)
    ~~~~~~~^^
    _driver()
Line 56 in <module> (Solution.py)
```

- https://docs.python.org/ja/3/builtins/exceptions.html#OverflowError

```
 exception OverflowError

    算術演算の結果が表現できない大きな値になった場合に送出されます。これは整数では起こりません (むしろ MemoryError が送出されることになるでしょう)。しかし、歴史的な理由のため、要求された範囲の外の整数に対して OverflowError が送出されることがあります。C の浮動小数点演算の例外処理は標準化されていないので、ほとんどの浮動小数点演算もチェックされません。
```

- `return 1 / self.myPow(x, -n)` で桁溢れを起こしている

```
x = 2.00
n = -200000000
```

- 

- `self.myPow(x*x, n // 2)`と書くとなぜかエラーは発生しない。
- ローカルでやってみる

```python
>>> from main import Solution
>>> sol = Solution()
>>> print(sol.myPow(2.00, -200000000))
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    print(sol.myPow(2.00, -200000000))
          ~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/home/yo/Projects/coding-practice/50_Pow/main.py", line 12, in myPow
    return 1 / self.myPow(x, -n)
               ~~~~~~~~~~^^^^^^^
  File "/home/yo/Projects/coding-practice/50_Pow/main.py", line 6, in myPow
    return self.myPow(x**2, n // 2)
           ~~~~~~~~~~^^^^^^^^^^^^^^
  File "/home/yo/Projects/coding-practice/50_Pow/main.py", line 6, in myPow
    return self.myPow(x**2, n // 2)
           ~~~~~~~~~~^^^^^^^^^^^^^^
  File "/home/yo/Projects/coding-practice/50_Pow/main.py", line 6, in myPow
    return self.myPow(x**2, n // 2)
           ~~~~~~~~~~^^^^^^^^^^^^^^
  [Previous line repeated 6 more times]
  File "/home/yo/Projects/coding-practice/50_Pow/main.py", line 8, in myPow
    return self.myPow(x**2, n // 2) * x
                      ~^^~
OverflowError: (34, 'Numerical result out of range')
```

- `float`が表現できる値の範囲はどこまで？
- `sys.float_info`
    - https://docs.python.org/ja/3/library/sys.html#sys.float_info

```
>>> import sys

## float で表現可能な正の有限値の最大値
>>> print(sys.float_info.max)
1.7976931348623157e+308

## float で表現可能な正の 正規化数 の最小値。
>>> print(sys.float_info.min)
2.2250738585072014e-308
```

- `1 / self.myPow(2.0, 200000000` の計算で分母が`sys.float_info.max`を超えるのは理解できる
- cpythonの計算方法を追ってみる
- 生成AIの力を借りながら追ってみると、以下のコードにいきつく
- https://github.com/python/cpython/blob/c76d734c1dbcce724cb570a541688406c28ad347/Objects/floatobject.c#L800

```c
    if (errno != 0) {
        /* We don't expect any errno value other than ERANGE, but
         * the range of libm bugs appears unbounded.
         */
        PyErr_SetFromErrno(errno == ERANGE ?｀PyExc_OverflowError :
                             PyExc_ValueError);
        return NULL;
    }
    return PyFloat_FromDouble(ix);
```

- コメントにlibmのバグの範囲は際限がないとかかれている。これはバグ？
- `errno == ERANGE`のとき、`PyExc_OverflowError`を返す
    - `ERANGE` Range error
- 細かくは終えなかったが、改めてコードを考える
- 問題文の条件が、`10＾4 <= x＾n <= 10＾4` なので、最終的な答えがPythonのfloatの範囲外になることはない
- 今回は、途中の計算で桁が溢れてしまっている
    - `n = -200000000`の計算途中で、`self.myPow(x**2, n // 2)`　を繰り返すため。
- `self.myPow(x**2, n // 2)` と書いても桁が溢れないように、`return self.myPow(1/x, -n)` と書いてみた。

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n > 0:
            if n % 2 == 0:
                return self.myPow(x**2, n // 2)
            else:
                return self.myPow(x**2, n // 2) * x
        elif n == 0:
            return 1.0
        else:
            return self.myPow(1/x, -n)
```

- またエラーがおきた。。。。
    - 1 / x すると誤差が積み重なるのか。。。。

```
x = -0.9999999968539456
n = -1669585506

Output:191.06373
Expected:191.06370
```
- LeetCodeのジャッジシステムがエンドユーザの求めるものと仮定すると、精度の観点で満たしていないコードになってしまう。
- しかたがないので、`self.myPow(x**2, n // 2)` とかかず、`self.myPow(x*x, n // 2)`を受け入れ、以下を最終的なコードとする


```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        if n > 0:
            if n % 2 == 0:
                return self.myPow(x * x, n // 2)
            else:
                return self.myPow(x * x, n // 2) * x
        elif n == 0:
            return 1.0
        else:
            return 1 / self.myPow(x, -n)
```


### 時間を測って書き直す
- 3回連続成功