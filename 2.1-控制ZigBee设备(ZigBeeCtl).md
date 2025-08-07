← [上一页: 2.接口(Interface)](2.接口(Interface)) | [下一页: 2.1.1 请求定义](ZigBee-2.1.1-请求定义)

---

## 2.1 控制ZigBee设备(ZigBeeCtl)

### 2.1.1 请求定义

| Type                | Definition       | Must | Description                                       |
|:--------------------|:-----------------|:-----|:--------------------------------------------------|
| Interface Name      | ZigBeeCtl        |      | 执行ZigBee设备相关操作                                    |
| Partial URL         | api.ZigBeeCtl    | Y    |                                                   |
| Data Format         | application/json | Y    |                                                   |
| Request Type        | HTTP POST        | Y    | 请求类型                                              |
| **Request Content** | **`id`**         | Y    | 消息id号                                             |
|                     | **`method`**     | Y    | ZigBeeCtl                                         |
|                     | **`system`**     |      | *系统级参数对象*                                         |
|                     | `ver`            | Y    | 1.0                                               |
|                     | `lang`           | Y    | en                                                |
|                     | `sign`           | Y    | 签名值                                               |
|                     | `userid`         | Y    | User ID                                           |
|                     | `appkey`         | Y    | appkey                                            |
|                     | `did`            | O    | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                   |
|                     | `time`           | Y    | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                    |
|                     | **`params`**     |      | *业务级参数对象*                                         |
|                     | `agt`            | Y    | 欲执行操作的智慧中心Id                                      |
|                     | `act`            | Y    | 动作名称                                              |
|                     | `actargs`        | O    | (可选)动作参数, 若操作不需参数则可不提供, 若提供则数据类型必须是JSON对象的序列化字符串。 |

### 2.1.2 范例

我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
did为DID_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：svrurl + PartialURL(svrurl以实际用户所在区域SvcURL为准)，例如：

https://{your-region-api-service}/app/api.ZigBeeCtl

### 请求信息：

```json
{
  "id": 10014,
  "method": "ZigBeeCtl",
  "system": {
    "ver": "1.0",
    "lang": "zh",
    "sign": "SIGN_XXXXXXXX",
    "userid": "1111111",
    "appkey": "APPKEY_XXXXXXXX",
    "did": "DID_XXXXXXXX",
    "time": 1541398596
  },
  "params": {
    "agt": "A3MAAABPADIQRzUwNTE5Mw",
    "act": "ListNodes"
  }
}
```

签名原始字符串为：

```
method:ZigBeeCtl,act:ListNodes,agt:A3MAAABPADIQRzUwNTE5Mw,time:1501151764,userid:111111,usertoken:USERTOKEN_XXXXXXXX,appkey:APPKEY_XXXXXXXX,apptoken:APPTOKEN_XXXXXXXX
```

### 回复信息：

若执行成功则返回：

```json
{
  "id": 10014,
  "code": 0,
  "message": {
    "homeid": 21463,
    "0": {
      "_added": true,
      "ExPainId": "F1D2F902559772D2",
      "Ieee": "00158D000150919D",
      "Value": {}
    },
    "14537": {
      "Ieee": "00158D0001DC5C28",
      "name": "lumi.plug",
      "manufacturerCode": 4447,
      "AllocateAddress": 1,
      "SecurityCapability": 0,
      "RxOnSleeping": 1,
      "DeviceType": 1,
      "ExPainId": "",
      "profile_id": 260,
      "PowerSource": 1,
      "AlternatePANCoordinator": 0,
      "Value": [
        {
          "writeOnly": false,
          "genre": 6,
          "id": "0006_1",
          "pollIntensity": 0,
          "units": "",
          "index": 0,
          "readOnly": false,
          "instance": 1,
          "type": "Unsigned_24",
          "label": "Basic"
        }
      ],
      "_added": true
    }
  }
}
```

### 若失败则返回：

```json
{
  "id": 10014,
  "code": "ErrCode",
  "message": "ErrMessage"
}
```

### 2.1.3 动作(act)定义

当前支持的act有如下：

| 动作(act)                | 动作参数(actargs)                                       | 描述                          |
|:-----------------------|:----------------------------------------------------|:----------------------------|
| ListNodes              | -                                                   | 列出智慧中心当前ZigBee设备集合          |
| GetNodeInfo            | {me或idx}                                            | 获取ZigBee设备节点信息              |
| SoftReboot             | -                                                   | 软重启智慧中心ZigBee模块             |
| Reset                  | -                                                   | 重置ZigBee模块                  |
| CancelCommand          | -                                                   | 取消正在执行的ZigBee命令             |
| GetNodeRSSI            | {me或idx}                                            | 查看ZigBee设备/网关的信号强度          |
| GetNodeTopology        | {me或idx, Topology_start}                            | 查看ZigBee设备/网关拓扑图            |
| RequestValue           | {me或idx, zcl, endpoint, attributeId}                | 查看ZigBee设备特定zcl下相关属性        |
| RefreshNodeInfo        | {me或idx}                                            | 刷新ZigBee设备所有相关簇的相关属性        |
| ExecuteDoorLockCommand | {me或idx, zcl, endpoint, command, command_data}      | 设置/查询/删除ZigBee门锁密码          |
| UpdateNetworkChannel   | {channel}                                           | 修改ZigBee网络信道                |
| SetValue               | {me或idx, zcl, endpoint, attributeId, attributeData} | 设置ZigBee设备特定zcl下相关属性        |
| SetCommand             | {me或idx, zcl, endpoint, commandData}                | 设置ZigBee设备特定zcl下相关命令        |
| StartOta               | {key}                                               | 升级某一类别的ZigBee设备的固件          |
| UpgradeModuleFW        | {bin, url}                                          | 升级智慧中心ZigBee模块的固件           |
| Native                 | {cmd, proc, ...}                                    | 高级命令，将直接使用动作参数设置命令，为将来扩展使用。 |

说明：关于如何指明具体ZigBee设备，可以使用参数me或idx，两者指明一个即可。  
其me为api.EpGetAll返回的设备的me属性，例如"6df0"，类型为string。  
其idx为api.ZigBeeCtl.ListNodes命令返回数据结构的key属性（需要把字符串类型转换为数字类型，具体见ListNodes描述），例如 1
，类型为number。

其idx也为api.EpGetAll方法返回的Ep数据的zg_nodeid属性。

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

### GetNodeInfo

获取ZigBee设备节点信息。该命令需要actargs参数提供me或idx属性，指示是哪个ZigBee节点。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "GetNodeInfo",
  "actargs": "{\"me\": \"6df0\"}"
}
```

返回的数据该ZigBee节点的相关规格以及属性的集合。具体参数的含义需要参考ZigBee标准。Response示例：

```json
{
  "code": 0,
  "message": {
    "Ieee": "000D6F000FE6E4E4",
    "name": "On/Off_Plug",
    "manufacturerCode": 4401,
    "AllocateAddress": 1,
    "SecurityCapability": 0,
    "RxOnSleeping": 1,
    "DeviceType": 1,
    "ExPainId": "",
    "profile_id": 260,
    "PowerSource": 1,
    "AlternatePANCoordinator": 0,
    "LastLQI": 0,
    "LastRSSI": 0,
    "Model_name": "SZ-ESW02N iJPZ3",
    "Manu_name": "Sercomm Corp.",
    "Hwver": 16,
    "Applver": 18,
    "Value": {
      "writeOnly": false,
      "genre": 6,
      "id": "0006_1",
      "pollIntensity": 0,
      "label": "Basic",
      "readOnly": false,
      "units": "",
      "index": 0,
      "type": "BOOL_8",
      "instance": 1,
      "value": 0,
      "default": 0
    },
    "_added": true
  }
}
```

- **Ieee**: 标识ZigBee设备的唯一标识码
- **name**: 标识ZigBee设备名称
- **manufacturerCode**: 标识生产商编码
- **manu_name**: 标识生产商名称
- **Model_name**: 标识设备模型名称
- **Hwver**: 标识设备硬件版本
- **LastRSSI/LastLQI**: 标识设备最近一次信号RSSI/LQI
- **BVMT**: Battery Voltage Min Threshold
- **BVT1**: Battery Voltage Threshold1
- **BVT2**: Battery Voltage Threshold 2
- **BVT3**: Battery Voltage Threshold 3
- **CVer**: Current File Version
- **Value**: 标识ZigBee设备 IOs 信息，可以直接参考EpGet/EpGetAll方法返回的设备data信息
- **IOLHver**: IO 门锁 leader 硬件版本号
- **IOLFver**: IO 门锁 leader 固件版本号
- **IODHver**: IO 门锁 门锁 硬件版本号
- **IODFver**: IO 门锁 门锁 硬件版本号
- **IOBHver**: IO 门锁 BLE 硬件版本号
- **IOBFver**: IO 门锁 BLE 硬件版本号
- **IOtype**: IO 门锁 型号
- **IOserial**: IO 门锁 序列号
- **IOBLEmac**: IO 门锁 BLE MAC
- **BtLevP**: 电池电量百分比

### SoftReboot

软重启智慧中心ZigBee模块。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "SoftReboot"
}
```

若执行成功则Response将返回：

```json
{
  "code": 0,
  "message": "Success"
}
```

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

### ExecuteDoorLockCommand

该指令根据command属性不同，可以设置/查询/删除 ZigBee门锁的密码用户和门卡用户

#### 1. 设置门锁密码用户

设置门锁密码用户，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `5` 指明是设置门锁密码用户
- **command_data**: `[]` 具体数据

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 5, \"command_data\": [0x29, 0, 5, 0x28, 1, 0x30, 0, 0x10, 4, 0x10, 0x32, 0x10, 0x32, 0x10, 0x32, 0x10, 0x34]}"
}
```

command_data参数说明：

- **0x29, 0, 5**: 指明需要操作的UserId，5表示UserId是5。DoorLock的UserId范围在`[1~254]`
  ，但具体可以填写的值需要参考门锁说明书，例如有些门锁限定范围是 `[1~240]` 。
- **0x28,1**: 指明UserStatus，1表示启用；3表示禁用；**0x30,0**: 指明UserType，其定义如下：0 Unrestricted User（默认）；1 Year
  Day
  Schedule User；2 Week Day Schedule User ；- 3 Master User；- 4 Non Access User

- **0x10,4**: 指明pin_code长度，4表示其长度为4位。

- **0x10, 0x32, 0x10, 0x32, 0x10, 0x32, 0x10, 0x34**: 指明4位pin_codeASCII码值，其格式为 `0x10`
  ,ASCII_Value, 0x10,ASCII_Value,...，如果pin_code长度为N，则会有N组 `0x10` , ASCII_Value。

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 5,
    "data_len": 1,
    "data": [
      0
    ]
  }
}
```

若执行失败，则返回的data为:[3]，其3指示错误码。其错误定义如下：

0: Success   
1: General failure   
2: Memory full   
3: Duplicate Code error

注意：如果原先userId指定的用户已经有设置，则必须先执行ExecuteDoorLockCommand{command `= 7` }
删除掉该用户，然后再执行ExecuteDoorLockCommand{command `= 5` } 设置用户，否则会返回错误。

#### 2. 查询门锁密码用户

一次只能查询一个密码用户的设置信息，必须提供UserID，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `6` 指明是查询门锁密码用户
- **command_data**: `[0x29,0,5]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 6, \"command_data\": [0x29, 0, 5]}"
}
```

command_data参数说明：

`0x29` ,0,5: 指明需要操作的UserId，5表示UserId是5。DoorLock的UserId范围请参考 设置门锁密码用户 说明。

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 6,
    "data_len": 9,
    "data": [
      5,
      0,
      1,
      0,
      4,
      255,
      255,
      255,
      255
    ]
  }
}
```

若查询的门锁用户不存在，则返回的data如下:[5,0,0,255,0]，指明userId `= 5` 不存在配置。

#### 3. 删除门锁密码用户

删除门锁密码用户，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `7` 指明是删除门锁密码用户
- **command_data**: `[0x29,0,5]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 7, \"command_data\": [0x29, 0, 5]}"
}
```

command_data参数说明：

`0x29, 0, 5` : 指明需要操作的UserId，5表示UserId是5。DoorLock的UserId范围请参考 设置门锁密码用户 说明。

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 7,
    "data_len": 1,
    "data": [
      0
    ]
  }
}
```

#### 4. 设置门锁门卡用户

设置门锁门卡用户，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `0x16` 指明是设置门锁门卡用户
- **command_data**: `[]` 具体数据

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 22, \"command_data\": [0x29, 0, 0xF4, 0x28, 1, 0x30, 0, 0x10 , 4, 0x10 , 0x32, 0x10, 0x32, 0x10, 0x32, 0x10 , 0x34]}"
}
```

command_data参数说明：

- **0x29,0,0xF4**: 指明需要操作的UserId， `0xF4` 表示UserId是0xF4。DoorLock的UserId范围在 `[1~254]`
  ，但具体可以填写的值需要参考门锁说明书，例如有些门锁限定范围是 `[242~250]` 。

- **0x28, 1**: 指明UserStatus，1表示启用；3表示禁用；
- **0x30, 0**: 指明UserType，其定义如下：- 0 Unrestricted User（默认）；- 1 Year Day Schedule User；- 2 Week Day Schedule
  User ；- 3 Master User；- 4 Non Access User
- **0x10, 4**: 指明门卡ID长度，4表示其长度为4位。
- **0x10, 0x32, 0x10, 0x32, 0x10, 0x32, 0x10, 0x34**: 指明4位门卡ID的ASCII码值，其格式为 `0x10`
  ,ASCII_Value, 0x10,ASCII_Value,...，如果pin_code长度为N，则会有N组 `0x10` , ASCII_Value。

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 0x16,
    "data_len": 1,
    "data": [
      0
    ]
  }
}
```

若执行失败，则返回的data为:[3]，其3指示错误码。其错误定义如下：

0: Success   
1: General failure   
2: Memory full   
3: Duplicate Code error

注意：如果原先userId指定的用户已经有设置，则必须先执行ExecuteDoorLockCommand{command `= 0x18`}
删除掉该用户，然后再执行ExecuteDoorLockCommand{command `= 0x16`} 设置用户，否则会返回错误。

#### 5. 查询门锁门卡用户

一次只能查询一个门卡用户的设置信息，必须提供UserID，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `0x17` 指明是查询门锁门卡用户
- **command_data**: `[0x29,0,0xF4]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 23, \"command_data\": [0x29, 0, 0xF4]}"
}
```

command_data参数说明：

0x29,0,0xF4: 指明需要操作的UserId，0xF4表示UserId是0xF4。DoorLock的UserId范围请参考 设置门锁门卡用户 说明。

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 0x17,
    "data_len": 9,
    "data": [
      0xF4,
      0,
      1,
      0,
      4,
      255,
      255,
      255,
      255
    ]
  }
}
```

若查询的门锁用户不存在，则返回的data如下:[0xF4,0,0,255,0]，指明userId=0xF4不存在配置。

#### 6. 删除门锁门卡用户

删除门锁门卡用户，其参数如下：

- **zcl**: `0x0101`
- **endpoint**: `1`
- **command**: `0x18` 指明是删除门锁门卡用户
- **command_data**: `[0x29,0,0xF4]`

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "ExecuteDoorLockCommand",
  "actargs": "{\"me\": \"6e04\", \"zcl\": 257, \"endpoint\": 1, \"command\": 24, \"command_data\": [0x29, 0, 0xF4]}"
}
```

command_data参数说明：

`0x29, 0, 0xF4` : 指明需要操作的UserId，0xF4表示UserId是0xF4。DoorLock的UserId范围请参考 设置门锁门卡用户 说明。

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "cmd": 7,
    "data_len": 1,
    "data": [
      0
    ]
  }
}
```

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

### SetCommand

设置ZigBee设备特定zcl下相关命令。其参数如下：

- **zcl**: 特定zcl
- **endpoint**: 特定endpoint
- **commandData**: 指明需要设置的命令数值

例如设置ZigBee人体存在感应器的指示灯开关（开），可以下发如下命令：

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "SetCommand",
  "actargs": "{\"me\": \"59ff\", \"zcl\": 0xef00, \"endpoint\": 1, \"commandData\": [0x21,0x00,0x00,0x21,0x01,0x6B,0x21,0x01,0x00,0x20,0x01]}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

注意：SetCommand 设置的ZigBee设备命令，可以通过使用基本API文档中的 EpGetAttrs 接口获取下发的命令的值，在 EpGetAttrs
接口的返回信息中我们用 `P_xxx` 来表示对应命令的当前值。

通过 SetCommand 下发的命令值，不一定全部都可以在 EpGetAttrs 中获取对应的下发命令值，具体根据 EpGetAttrs 实际返回值为准。

SetCommand 命令根据设备的类型进行下发参考：

| 设备类型（cls）   | 命令名    | 动作参数(actargs)                                                                                                                                                                | P_xx  |
|:------------|:-------|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------|
| **人体存在感应器** | 检测微动状态 | zcl: `0xef00`, endpoint: 1, commandData:<br>打开： `[0x21,0x00,0x00,0x21,0x01,0x6E,0x21,0x01,0x00,0x20,0x01]`<br>关闭： `[0x21,0x00,0x00,0x21,0x01,0x6E,0x21,0x01,0x00,0x20,0x00]` | P_JOG |
|             | 检查存在状态 | zcl: `0xef00`, endpoint: 1, commandData:<br>打开： `[0x21,0x00,0x00,0x21,0x01,0x6F,0x21,0x01,0x00,0x20,0x01]`<br>关闭： `[0x21,0x00,0x00,0x21,0x01,0x6F,0x21,0x01,0x00,0x20,0x00]` | P_PSE |
|             | 指示灯开关  | zcl: `0xef00`, endpoint: 1, commandData:<br>打开： `[0x21,0x00,0x00,0x21,0x01,0x6B,0x21,0x01,0x00,0x20,0x01]`<br>关闭： `[0x21,0x00,0x00,0x21,0x01,0x6B,0x21,0x01,0x00,0x20,0x00]` | P_LED |

| 设备类型（cls）      | 命令名       | 动作参数(actargs)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | P_xx  |
|:---------------|:----------|:---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------|
| **ZG#TS06012** | 灵敏度设置     | zcl: `0xef00`, endpoint: 1, commandData:<br>灵敏度设置范围为0-100%，delta=10<br>默认值（设置40%）：<br>`[0x21,0x00,0x00,0x21,0x02,0x02,0x21,0x04,0x00,0x23,0x28,0x00,0x00,0x00]`<br>设置需要将以上默认数组值中按数组索引从0算起的第10个索引值设置为你需要设置的值。<br>如设置为50%，则下发commandData：<br>`[0x21,0x00,0x00,0x21,0x02,0x02,0x21,0x04,0x00,0x23,0x32,0x00,0x00,0x00]`                                                                                                                                                                                                                                                                                                       | P_SES |
|                | 动态持续时间(秒) | zcl: `0xef00`, endpoint: 1, commandData:<br>设置30s： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x00]`<br>设置1min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x01]`<br>设置2min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x02]`<br>设置3min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x03]`<br>设置5min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x04]`<br>设置10min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x05]`<br>设置20min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x06]`<br>设置30min： `[0x21,0x00,0x00,0x21,0x04,0x6A,0x21,0x01,0x00,0x20,0x07]` | P_DT  |
|                | 照度补偿系数    | zcl: `0xef00`, endpoint: 1, commandData:<br>照度补偿系数范围为1-10倍，delta=1<br>默认值（设置4倍）：<br>`[0x21,0x00,0x00,0x21,0x02,0x70,0x21,0x04,0x00,0x23,0x04,0x00,0x00,0x00]`<br>设置需要将以上默认数组值中按数组索引从0算起的第10个索引值设置为你需要设置的值。<br>如设置为1倍，则下发commandData：<br>`[0x21,0x00,0x00,0x21,0x02,0x70,0x21,0x04,0x00,0x23,0x01,0x00,0x00,0x00]`                                                                                                                                                                                                                                                                                                          | P_LXC |

| 设备类型（cls）      | 命令名    | 动作参数(actargs)                                                                                                                                                       | P_xx  |
|:---------------|:-------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------|:------|
| **ZG#TS06012** | 照度差值设置 | zcl: `0xef00`, endpoint: 1, commandData:<br>照度差值范围为10-100Lux，delta=10<br>默认值（设置10Lux）：<br>`[0x21,0x00,0x00,0x21,0x02,0x66,0x21,0x04,0x00,0x23,0x0A,0x00,0x00,0x00]` | P_LXD |

### StartOta

升级同一类别的ZigBee设备的固件版本。

其参数如下：

- **key**: 指明ZigBee设备需要升级到的特定的固件版本key

有关key定义请参考： api.EpMaintOtaFiles 接口描述有关升级状态的查询请参考： api.EpMaintOtaTasks 接口描述

升级命令下发指令如下：   
Request参数示例：

```json
{
  "agt": "AGT",
  "act": "StartOta",
  "actargs": "{\"key\": \"FL01_ZG10370104_00000002\"}"
}
```

#### 若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

注意：该接口现在支持升级特定ZigBee设备的固件版本。

若需要升级特定ZigBee设备，除了提供key参数之外，还需要提供 me参数。并且key的格式必须为"FL01_ZG_IO_INNER_XXXXXXXX" 或者为"
FL01_ZG_IO_OUTER_XXXXXXXX"，XXXXXXX为特定版本数字。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "StartOta",
  "actargs": "{\"key\": \"FL01_ZG_IO_INNER_00100200\", \"me\": \"3700\"}"
}
```

### UpgradeModuleFW

升级智慧中心ZigBee模块固件版本。

其参数如下：

- **bin**: 提供ZigBee模块的固件的内容，其内容为固件的原始内容的Base64编码
- **url**: 指明ZigBee模块的固件的URL地址

#### 提示：

bin与url参数必须提供一个，若提供了bin则优先采用bin提供的固件内容，否则将依据url指明的地址下载固件内容。

升级命令下发指令如下：

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "UpgradeModuleFW",
  "actargs": "{\"url\": \"http://www.ilifesmart.com/upgrade/LSZG01AGT/LSZG01AGTv0.1.0.6.bin\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

### Native

Native为高级指令，它可以完成如下的功能的执行：

#### 1. 获取智慧中心ZigBee模块固件版本

其参数如下：   
cmd: "ctl"   
proc: "get_network_version"   
查询命令下发指令如下：   
Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"get_network_version\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "LSZG01AGT:0.1.0.7"
}
```

#### 2. 获取ZigBee设备固件版本

其参数如下：   
cmd: "ctl"   
proc: "RequestValue"   
me: "THE_ME"   
zcl: 0x0019,   
endpoint: 1,   
attributeId: 0x0002,   
toServer: 1

查询命令下发指令如下：

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"RequestValue\", \"me\": \"THE_ME\", \"zcl\": 25, \"endpoint\": 1, \"attributeId\": 2, \"toServer\": 1}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "state": 0,
    "addr_id": 2,
    "data": [
      0,
      0,
      0,
      36
    ],
    "zcl": 25
  }
}
```

返回的message.data便是需要查询的ZigBee设备的固件版本号。

#### 3. 通知设备OTA升级

其参数如下：   
cmd: "ctl"   
proc: "OtaImageNotify"   
me: "THE_ME" 需要填写实际的ZigBee设备的me属性   
manufacturer_code: 4451,   
image_type: 1,   
newfile_version: 4,

查询命令下发指令如下：

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"OtaImageNotify\", \"newfile_version\": 4, \"image_type\": 1, \"manufacturer_code\": 4451, \"me\": \"THE_ME\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

#### 提示：manufacturer_code,image_type,newfile_version参数如何获取？

参考升级的OTA文件，例如OTA文件为"FL01_ZG11630001_00000004"，则其manufacturer_code为0x1163(十进制为4451)
，image_type为0x0001(十进制为1)，newfile_version为0x00000004(十进制为4)。


---

← [上一页: 2.接口(Interface)](2.接口(Interface)) | [下一页: 2.1.1 请求定义](ZigBee-2.1.1-请求定义)

[📋 返回目录](Home)