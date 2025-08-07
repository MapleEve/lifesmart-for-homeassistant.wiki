← [上一页: 2.5.2 ALM0009系列告警](ZigBee-2.5.2-ALM0009系列告警) | [下一页: 2.5.4 动态/门禁感应器ALM告警](ZigBee-2.5.4-动态门禁感应器ALM告警)

---

### 2.5.3 门锁ALM告警

门锁告警特指ZigBee门锁设备的告警，ALM告警其IO名称的组成为 "ALM+endpoint" ，例如："ALM1"，"ALM2"。

其Value值定义如下：

| Attribute Bit Number (第Bit位) | Description描述                     |
|:-----------------------------|:----------------------------------|
| 0                            | UnknownOrMfgSpecific              |
| 1                            | LockFailureInvalidPINorID         |
| 2                            | LockFailureInvalidSchedule        |
| 3                            | UnlockFailureInvalidPINorID       |
| 4                            | UnlockFailureInvalidSchedule      |
| 5                            | Non-Access User Operational Event |

注：门锁ALM告警IO仅存在于ZigBee门锁设备下面。


---

← [上一页: 2.5.2 ALM0009系列告警](ZigBee-2.5.2-ALM0009系列告警) | [下一页: 2.5.4 动态/门禁感应器ALM告警](ZigBee-2.5.4-动态门禁感应器ALM告警)

[📋 返回目录](Home)