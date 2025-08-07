← [上一页: GetNodeRSSI](ZigBee-GetNodeRSSI) | [下一页: RequestValue](ZigBee-RequestValue)

---

### GetNodeTopology

获取ZigBee设备/网关拓扑图。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "GetNodeTopology",
  "actargs": "{\"me\": \"6df0\", \"Topology_start\": 0}"
}
```

Topology_start 指明拓扑起始跳数，在拓扑网络很复杂的时候，可以略过前面的拓扑，直接查看后面的拓扑图。

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "place": 3,
    "count": 5,
    "node_tab": [
      {
        "Device_Type": 0,
        "meid": "",
        "nodeid": 0,
        "Relationship": 0
      },
      {
        "Device_Type": 2,
        "meid": "8015",
        "nodeid": 22284,
        "Relationship": 1
      },
      {
        "Device_Type": 2,
        "meid": "8017",
        "nodeid": 10639,
        "Relationship": 1
      }
    ]
  }
}
```

node_tab 为发现的路由表，其参数说明如下：

- **Device_Type**: 指示设备类型，0:Coordinator; 1:Router; 2:End Device
- **Relationship**: 指示节点关系，0:父节点; 1:子节点; 2:兄弟节点
- **meid**: 指示LifeSmart节点Id，等于""指示为网关节点
- **nodeid**: 指示ZigBee节点的nodeid

| 提示            | 说明                               |
|:--------------|:---------------------------------|
| 如何指明是ZigBee网关 | nodeid属性=0，注意是Number类型0，而非字符串"0" |


---

← [上一页: GetNodeRSSI](ZigBee-GetNodeRSSI) | [下一页: RequestValue](ZigBee-RequestValue)

[📋 返回目录](Home)