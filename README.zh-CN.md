# Cutline Engineering

**最小安全改动。不要膨胀。不要省闸门。**

Cutline 是一套给 AI coding agent 用的极简工程纪律。它借鉴“懒资深工程师”的好部分：先删、先复用、平台能力优先、标准库优先、不造未来用不到的抽象；但补上通用极简主义常漏掉的一件事：生产安全。

一句话：

> 切到最小安全线：删废代码，复用旧路径，平台和标准库优先，提交最小可追踪 diff，并用真实输出验收。绝不裁掉回滚、校验、鉴权、ledger、可访问性和安全边界。

## 为什么需要它

AI agent 默认容易过度建设：

- 一个实现配一个 interface
- 一个产品配一个 factory
- 没人设置的 config
- 标准库能做却加依赖
- 窄 bug 变成大重构
- “为以后扩展”的假灵活
- 写长解释，不做真实验收

Cutline 的目标是在代码写出来之前，就把这些膨胀拦住。

## 梯子

加代码前，按顺序停在第一个成立的地方：

1. **这个东西需要存在吗？** 只是猜测未来需要，就不做。
2. **能不能删？** 删除死分支、假灵活、重复状态。
3. **平台已有吗？** HTML、CSS、DB constraint、浏览器 API、systemd、shell。
4. **标准库已有吗？** 日期、URL、CSV、JSON、sqlite、路径、hash、解析。
5. **仓库已有吗？** 先搜旧 helper / 旧模式，再写新的。
6. **能不能只做一个局部改动？** 优先 patch 当前文件，别顺手建模块。
7. **最后才写最小可用代码。**

## 硬覆盖：这里不能偷懒

绝不能省：

- 信任边界的输入校验
- 鉴权和权限检查
- 支付 / webhook / 订单路径的幂等
- 生产改动前的回滚点
- 钱 / live 改动的审计或 ledger
- 交易或金融系统的 account-state 验收
- 防止数据丢失的错误处理
- 公共 UI 的基础可访问性
- secrets / token 的安全边界
- 用户明确要求保留的行为

如果安全要求让 diff 变大，就接受更大的 diff。目标不是代码少，而是废代码少。

## 用法

把 `AGENTS.md` 放进项目，或在 Hermes 兼容 agent 中加载 `skills/cutline/SKILL.md`。

紧凑提示词：

```text
Use Cutline Engineering discipline:
- delete/reuse before adding;
- platform/native/stdlib/repo helper before new dependency;
- no speculative abstraction, factory, interface, config, queue, or cache without a second real use or measured pain;
- minimal diff only, no surrounding refactor;
- keep safety gates: validation, idempotency, rollback, ledger, auth, accessibility, security, real verification;
- after changes, run the smallest meaningful check and report exact output.
```

## License

MIT.
