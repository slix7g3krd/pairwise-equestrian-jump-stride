# pairwise-equestrian-jump-stride

## 领域

游戏、图形与多媒体

## 主题

马术障碍与步幅起跳

## 说明

步幅缓存失效、动画事件去重、落杆权威同步。

初始状态下 `game/equestrian.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
