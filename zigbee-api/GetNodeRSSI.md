← [上一页: CancelCommand](ZigBee-CancelCommand) | [下一页: GetNodeTopology](ZigBee-GetNodeTopology)

---

### GetNodeRSSI

获取ZigBee设备/网关的信号强度/背噪强度。  
该接口对ZigBee设备返回的是信号强度，对ZigBee网关返回的是背噪强度。

#### 获取ZigBee设备的信号强度

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "GetNodeRSSI",
  "actargs": "{\"me\": \"6df0\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": -12.34509803921569
}
```

#### 获取ZigBee网关的背噪强度

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "GetNodeRSSI",
  "actargs": "{\"me\": 0}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": -100
}
```

提示：如何指明是ZigBee网关，设置me属性 `= 0` ， 注意是Number类型0，而非字符串 `"0"` ；

注意：ZigBee设备返回的是信号强度，其值越接近0表示信号强度越好。  
注意：ZigBee网关返回的是背噪强度，其值越接近0表示背噪越强，信号越差。


---

← [上一页: CancelCommand](ZigBee-CancelCommand) | [下一页: GetNodeTopology](ZigBee-GetNodeTopology)

[📋 返回目录](Home)