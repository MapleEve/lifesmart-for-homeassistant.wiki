← [上一页: SoftReboot](ZigBee-SoftReboot) | [下一页: CancelCommand](ZigBee-CancelCommand)

---

### Reset

重置智慧中心ZigBee模块。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "Reset"
}
```

若执行成功则Response将返回：

```json
{
  "code": 0,
  "message": "success"
}
```

注意：该操作会清除ZigBee模块网关的所有数据，请谨慎调用。


---

← [上一页: SoftReboot](ZigBee-SoftReboot) | [下一页: CancelCommand](ZigBee-CancelCommand)

[📋 返回目录](Home)