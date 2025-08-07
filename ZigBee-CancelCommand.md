← [上一页: Reset](ZigBee-Reset) | [下一页: GetNodeRSSI](ZigBee-GetNodeRSSI)

---

### CancelCommand

取消正在执行的ZigBee命令。

主要用在添加/删除ZigBee设备的过程中。由于添加/删除操作会进行设备对码，耗时会比较久，若想中途取消操作则可以执行CancelCommand命令。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "CancelCommand"
}
```

若执行成功则Response将返回：

```json
{
  "code": 0,
  "message": "success"
}
```


---

← [上一页: Reset](ZigBee-Reset) | [下一页: GetNodeRSSI](ZigBee-GetNodeRSSI)

[📋 返回目录](Home)