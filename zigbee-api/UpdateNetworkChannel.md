← [上一页: ExecuteDoorLockCommand](ExecuteDoorLockCommand) | [下一页: SetValue](ZigBee-SetValue)

---

### UpdateNetworkChannel

修改ZigBee网络信道。

其参数如下：

- **channel**: 想要设置的ZigBee网络信道，推荐通道为: 11, 15, 20, 25

例如想要切换ZigBee网络信道至20，可以下发如下命令：  
Request参数示例：

```json
{
  "agt": "AGT",
  "act": "UpdateNetworkChannel",
  "actargs": {
    "channel": 20
  }
}
```

若执行成功则Response如下：

`{"code": 0, "message": "success"}`

#### 注意：

切换ZigBee网络的信道会导致网络下所有的设备重新连接，若无必要，请不要随意切换ZigBee网络的信道。并且选择ZigBee网络的信道也需要慎重考虑与环境网络，例如Wi-Fi网络的冲突。请优先使用我们推荐的信道
11, 15, 20, 25。

提示：如何查询当前ZigBee网络信道  
可以调用ZigBeeCtl请求，参数为：

```json
{
  "agt": "AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"get_network_state\"}"
}
```

若执行成功，则Response如下：

```json
{
  "code": 0,
  "message": "nodeId : 0; PinId : 52775; Channel : 20"
}
```

Channel指示当前的网络信道。


---

← [上一页: ExecuteDoorLockCommand](ExecuteDoorLockCommand) | [下一页: SetValue](ZigBee-SetValue)

[📋 返回目录](Home)