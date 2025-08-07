← [上一页: GetNodeTopology](ZigBee-GetNodeTopology) | [下一页: RefreshNodeInfo](ZigBee-RefreshNodeInfo)

---

### RequestValue

查看ZigBee设备特定zcl下相关属性。

其参数如下：

- **zcl**: 特定zcl
- **endpoint**: 特定endpoint
- **attributeId**: 指明需要设置的属性ID

例如刷新一个Lock设备的用户密码配置列表，可以下发如下命令：

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "RequestValue",
  "actargs": "{\"me\":\"6df0\", \"zcl\": 0x0000 , \"endpoint\": 1, \"attributeId\": 0x0005}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "zcl": 0,
    "state": 0,
    "addr_id": 5,
    "data": [
      108,
      117,
      109,
      105,
      46,
      112,
      108,
      117,
      103
    ]
  }
}
```

注意：ZigBee设备如果符合LifeSmart设备规范，将可以直接使用api.EpSet命令控制。而且对于符合LifeSmart设备规范的设备，我们建议使用api.EpSet命令进行控制,并且使用api.EpGet系列接口获取设备属性值，关于api.Ep系列命令请参考《LifeSmart云平台服务接口》。

RequestValue指令可以获取ZigBee设备的相应属性，常见的属性获取列举如下：

#### 1. 获取ZigBee设备LQI属性

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "RequestValue",
  "actargs": "{\"me\": \"THE_ME\", \"zcl\": 0x0b05, \"endpoint\": 1, \"attributeId\": 0x011c}"
}
```

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "state": 0,
    "addr_id": 284,
    "data": [
      254
    ],
    "zcl": 2821
  }
}
```

#### 2. 获取ZigBee设备RSSI属性

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "RequestValue",
  "actargs": "{\"me\": \"THE_ME\", \"zcl\": 0x0b05, \"endpoint\": 1, \"attributeId\": 0x011d}"
}
```

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "state": 0,
    "addr_id": 285,
    "data": [
      242
    ],
    "zcl": 2821
  }
}
```


---

← [上一页: GetNodeTopology](ZigBee-GetNodeTopology) | [下一页: RefreshNodeInfo](ZigBee-RefreshNodeInfo)

[📋 返回目录](Home)