← [上一页: 2.1.3 动作(act)定义](2.1.3-动作(act)定义) | [下一页: GetNodeInfo](ZigBee-GetNodeInfo)

---

### ListNodes

列出智慧中心当前ZigBee设备集合，此列表也将包含智慧中心ZigBee模块网关本身。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ListNodes"
}
```

返回的数据是JSON对象结构。KEY指示ZigBee设备的nodeId(idx)属性

- **0** 为ZigBee网关的nodeId，因此"0" KEY特指ZigBee网关的节点信息
- 其它数字类型字符串是ZigBee子设备的nodeId(idx)，例如示例中的 "14537"，其值指示该ZigBee设备的节点信息
- **"homeid"** 是特殊的KEY，指示ZigBee网络的PanID，例如2.1.2示例中的 21463

详细参数请参考2.1.2示例。

需要注意的是 ListNodes返回的key是字符串类型(String)，但Node的idx是数字类型(number)
，在执行其它act例如：GetNodeInfo、IsFailedNode等若需要传递idx属性，则idx需要为number类型，可以把ListNodes返回的key转换成数字做为idx。


---

← [上一页: 2.1.3 动作(act)定义](2.1.3-动作(act)定义) | [下一页: GetNodeInfo](ZigBee-GetNodeInfo)

[📋 返回目录](Home)