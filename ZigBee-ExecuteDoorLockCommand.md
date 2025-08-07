← [上一页: 2.6 Zigbee设备特定指令说明](2.6-Zigbee设备特定指令说明) | [下一页: 返回数据说明：](ZigBee-返回数据说明)

---

### ExecuteDoorLockCommand

该指令根据command属性不同，可以设置/查询/删除 ZigBee门锁的密码用户和门卡用户

#### 1. 设置门锁用户

设置门锁用户，包括密码与IC门卡用户，其参数如下：

- **zcl**: `0x0fa0`
- **endpoint**: `1`
- **command**: `0x6031` 指明是设置门锁密码/IC用户
- **command_data**: `[]` 具体数据

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 0x0fa0, \"endpoint\": 1, \"command\": 0x06031, \"command_data\": [0x29, 0x00, 0x0b, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x01, 0x05, 0x04, 0x32, 0x32, 0x32, 0x33]}"
}
```

command_data参数说明：

- **0x29, 0x00, 0x0b**: 指明需要操作的UserId。0x29 : 标识是用户Id数据；0x00 : Master Id，可以为 0x00~0x09 ；0x0b :
  用户Id在Master Id为 0x00 时范围为 0x0a~0x63 ；在Master Id为 0x01~0x09 时范围为 0x00~0x63 ；
- **0x00, 0x00, 0x00, 0x00**: 指明有效开始时间，为UTC时间戳，单位秒；
- **0x00, 0x00, 0x00, 0x00**: 指明有效结束时间，为UTC时间戳，单位秒；
- **0x00, 0x00**: 保留字节；
- **0x01**: 操作类型， 0x01 :新添加； 0x02 :变更；
- **0x05**: 指明认证类型，其定义如下：- 0x01 owner PIN, 认证数据为12bytes；- 0x02 master PIN，认证数据为10bytes；- 0x03
  用户IC(
  16bytes) + PIN (3bytes)，认证数据19bytes，如果IC不满16字节，需在后面补0；0x04 用户IC(16bytes)
  ，认证数据16bytes，如果不满16字节，需在后面补0；0x05 用户PIN(8bytes)，可以设置为 4~8 字节。PIN的长度可以通过"数据长度"来设置；-
  0x06 一次性 PIN(11bytes)，认证数据11bytes；
- **0x04**: 指明认证数据长度，4表示其长度为4位。
- **0x32, 0x32, 0x32, 0x33**: 认证数据，为ASCII码值。

```json
{
  "code": 0,
  "message": {
    "cmd": 0x6030,
    "data_len": 3,
    "data": [
      0x01,
      0x00,
      0x0b
    ]
  }
}
```

返回数据说明：  
cmd指示应答，这里为0x6030；  
data为3个byte长度的数据，其值说明如下：

- **0x01**: 返回值- 0x01 成功- 0x02 已经完成最大用户录入- 0x03 密码重复(对应同一个master下面重复)- 0x04 卡重复(
  对应master下面或者其它master下面已经存在)- 0x0N 其它错误

- **0x00**: Master Id
- **0x0b**: 用户Id

#### 2. 查询门锁用户

一次只能查询一个门锁用户的设置信息，必须提供UserID，其参数如下：

- **zcl**: `0x0fa0`
- **endpoint**: `1`
- **command**: `0x6061` 指明是查询门锁用户
- **command_data**: `[0x29,0x00,0x0b]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 0x0fa0, \"endpoint\": 1, \"command\": 0x6061, \"command_data\": [0x29, 0x00, 0x0b]}"
}
```

command_data参数说明：

- **0x29, 0x00, 0x0b**: 指明需要操作的UserId。0x29 : 标识是用户Id数据；0x00 : Master Id，可以为 0x00~0x09 ；0x0b :
  用户Id在Master
  Id为 0x00 时范围为 0x0a~0x63 ；在Master Id为 0x01~0x09 时范围为 0x00~0x63 ；

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 0x6060,
    "data_len": 19,
    "data": [
      0x01,
      0x00,
      0x0b,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      5,
      4,
      50,
      50,
      50,
      51
    ]
  }
}
```

#### 返回数据说明：

cmd指示应答，这里为0x6060；data_len指示data数据为19个byte长度的数据，其值说明如下：

- **0x01**: 返回值- 0x01 成功- 0x02 Master Id不存在- 0x03 用户Id不存在

- **0x00**: Master Id
- **0x0b**: 用户Id
- **0x00, 0x00, 0x00, 0x00**: 指明有效开始时间，为UTC时间戳，单位秒；
- **0x00, 0x00, 0x00, 0x00**: 指明有效结束时间，为UTC时间戳，单位秒；
- **0x00, 0x00**: 保留字节；
- **5**: 指明认证类型，具体值定义请参考 添加门锁用户 说明
- **4**: 指明认证数据长度
- **50, 50, 50, 51**: 认证数据(PIN、IC等)

#### 3. 删除门锁用户

删除门锁用户，其参数如下：

- **zcl**: `0x0fa0`
- **endpoint**: `1`
- **command**: `0x6041` 指明是删除门锁用户
- **command_data**: `[0x29,0x00,0x0b]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 0x0fa0, \"endpoint\": 1, \"command\": 0x6041 , \"command_data\": [0x29, 0x00 , 0x0b]}"
}
```

command_data参数说明：

- **0x29, 0x00, 0x0b**: 指明需要操作的UserId。0x29 : 标识是用户Id数据；0x00 : Master Id，可以为 0x00~0x09 ；0x0b :
  用户Id在Master Id为 0x00 时范围为 0x0a~0x63 ；在Master Id为 0x01~0x09 时范围为 0x00~0x63 ；

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 0x6040,
    "data_len": 3,
    "data": [
      0x01,
      0x00,
      0x0b
    ]
  }
}
```

返回数据说明：  
cmd指示应答，这里为0x6040；  
data为3个byte长度的数据，其值说明如下：

- **0x01**: 返回值- 0x01 删除成功- 0x02 Master Id不存在- 0x03 用户Id不存在
- **0x00**: Master Id
- **0x0b**: 用户Id

提示：如果删除用户的时候，如果用户Id设置为0xff，则将会删除该Master下所有的用户。

#### 4. 查询门锁信息

查询门锁信息，其参数如下：

- **zcl**: `0x0fa0`
- **endpoint**: `1`
- **command**: `0x6071` 指明是查询门锁信息
- **command_data**: `[]` 具体数据

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 0x0fa0, \"endpoint\": 1, \"command\": 0x6071, \"command_data\": []}"
}
```

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 0x6070,
    "data_len": 85,
    "data": [
      0,
      0,
      0,
      0,
      0,
      1,
      1,
      38,
      0,
      0,
      0,
      0,
      50,
      90,
      0,
      3,
      0,
      105,
      83,
      76,
      45,
      48,
      48,
      49,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      76,
      1,
      0,
      0,
      236,
      212,
      128,
      93,
      52,
      48,
      56,
      66,
      49,
      57,
      51,
      51,
      49,
      48,
      48,
      49,
      49,
      51,
      1,
      8,
      0,
      13,
      111,
      0,
      18,
      255,
      70,
      28,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      213,
      184,
      201,
      154,
      28,
      232
    ]
  }
}
```


---

← [上一页: 2.6 Zigbee设备特定指令说明](2.6-Zigbee设备特定指令说明) | [下一页: 返回数据说明：](ZigBee-返回数据说明)

[📋 返回目录](Home)