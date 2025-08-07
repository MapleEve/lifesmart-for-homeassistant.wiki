← [上一页: RequestValue](ZigBee-RequestValue) | [下一页: ExecuteDoorLockCommand](ExecuteDoorLockCommand)

---

### RefreshNodeInfo

刷新ZigBee设备所有簇的相关属性。主要用于批量刷新ZigBee设备的相关簇的属性。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "RefreshNodeInfo",
  "actargs": "{\"me\": \"6e04\"}"
}
```

若执行成功则Response将返回：

```json
{
  "code": 0,
  "message": "Success"
}
```

提示：若 `me = "all"` ，则刷新该ZigBee网关下所有ZigBee设备的包含的簇的信息。


---

← [上一页: RequestValue](ZigBee-RequestValue) | [下一页: ExecuteDoorLockCommand](ExecuteDoorLockCommand)

[📋 返回目录](Home)