← [上一页: UpdateNetworkChannel](UpdateNetworkChannel) | [下一页: SetCommand](ZigBee-SetCommand)

---

### SetValue

设置ZigBee设备特定zcl下相关属性。其参数如下：

- **zcl**: 特定zcl
- **endpoint**: 特定endpoint
- **attributeId**: 指明需要设置的属性ID
- **attributeData**: 指明需要设置的属性数值

#### 设置电池类设备的低电压门限，参数选择如下：

- **zcl**: 固定为 `0x0001`
- **endpoint**: 固定为 1
- **attributeId**: 可选值有如下：

- **BatteryVoltageMinThreshold**: 0x0036
- **BatteryVoltageThreshold1**: 0x0037
- **BatteryVoltageThreshold2**: 0x0038
- **BatteryVoltageThreshold3**: 0x0039

- **attributeData**: 为2个bytes值，第一个byte固定为 `0x20` ，第二个byte为需要设置的低电压门限值，其值是电压值，例如 `0x13`
  指明其电压值为 `1.9v` ，当电压低于1.9v就会触发越限。

例如设置ZigBee设备的低电压门限，可以下发如下命令：

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "SetValue",
  "actargs": "{\"me\": \"6df0\", \"zcl\": 0x0001, \"endpoint\": 1, \"attributeId\": 0x0037, \"attributeData\": [0x20, 0x13]}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```


---

← [上一页: UpdateNetworkChannel](UpdateNetworkChannel) | [下一页: SetCommand](ZigBee-SetCommand)

[📋 返回目录](Home)