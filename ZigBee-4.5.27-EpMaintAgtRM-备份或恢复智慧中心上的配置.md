← [上一页: 4.5.26 EpMaintOtaTasks 查看或维护智慧中心上的OTA任务列表](ZigBee-4.5.26-EpMaintOtaTasks-查看或维护智慧中心上的OTA任务列表) | [下一页: 4.5.28 EpMaintCartFiles 查看或维护智慧中心上的Cart文件列表](CloudAPI-4.5.28-EpMaintCartFiles-查看或维护智慧中心上的Cart文件列表)

---

### 4.5.27 EpMaintAgtRM 备份或恢复智慧中心上的配置

#### 4.5.27.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                                  |
|:--------------------|:-----------------|:---|:--------------------------------------------------------------------|
| Interface Name      | EpMaintAgtRM     |    | 备份或恢复智慧中心的配置，包括子设备以及AI所有的配置数据                                       |
| Partial URL         | api.EpMaintAgtRM | Y  |                                                                     |
| Content Type        | application/json | Y  |                                                                     |
| HTTP Method         | POST             | Y  |                                                                     |
| **Request Content** | **system**       |    |                                                                     |
|                     | &emsp;`ver`      | Y  | 1.0                                                                 |
|                     | &emsp;`lang`     | Y  | en                                                                  |
|                     | &emsp;`sign`     | Y  | 签名值                                                                 |
|                     | &emsp;`userid`   | Y  | User ID                                                             |
|                     | &emsp;`appkey`   | Y  | appkey                                                              |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                     |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                        |
|                     | **method**       | Y  | EpMaintAgtRM                                                        |
|                     | **params**       |    |                                                                     |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                                                              |
|                     | &emsp;`act`      | Y  | 操作指令，类型为字符串，当前可以为如下：<br/>- backup：备份智慧中心的配置<br/>- restore：恢复智慧中心的配置 |

| | &emsp;`actargs`    | Y | 操作指令参数，数据为JSON对象的序列化字符串。操作指令参数与操作指令一一对应，定义如下：<br/>-
backup：{nids，pwd}，nids参数指明需要备份的模块，一般情况下可以不提供，pwd参数指明加密密码，下次执行恢复时必须提供相同的密码。<br/>-
restore: {cont, pwd,
neednids}，cont参数指明备份数据内容，pwd参数指明密码，neednids参数用于仅恢复部分数据，指明仅需要恢复的模块数据，一般不需要提供该属性。 |
| | **id**             | Y | 消息id号 |

#### 4.5.27.2 范例 - Backup

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

##### 请求地址：

Svrurl+PartialURL，例如： `https://api.ilifesmart.com/app/api.EpMaintAgtRM`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpMaintAgtRM",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "act": "backup",
    "actargs": "{\"pwd\": \"ls0000\"}"
  }
}
```

##### 签名原始字符串：

```
method:EpMaintAgtRM, act:backup,actargs:{"pwd": "ls0000"},agt:AGT_xxxxxxxx, time:1447639497, userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "Q2NfTiRxQB5PLjxfxzlVQ10xLjhPeioiIiA9SBJDUG1......"
}
```

返回数据说明：message：即为返回的备份的原始数据，该数据经过加密，不可读取。

**注意：**

备份操作是直接从智慧中心上获取数据的，所以智慧中心必须要在线，若智慧中心不在线则将无法完成备份操作。

#### 4.5.27.3 范例 - Restore

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpMaintAgtRM",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "act": "restore",
    "actargs": "{\"cont\": \"Q2NfTiRxQB5PLjxfxzlVQ10xLjhPeioiIiA9SBJDUG1......\", \"pwd\": \"ls0000\"}"
  }
}
```

##### 签名原始字符串：

```
method:EpMaintAgtRM, act:restore, actargs:{"cont": "Q2NfTiRxQB5PLjxfXz1VQ10xLjhPeioiIiA9SBJDUG1......","pwd": "ls0000"}, agt:AGT_xxxxxxxx, time:1447639497, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "rets": {
      "cfg/rf3": true,
      "cfg/rf6": true,
      "me": true,
      "zigbee": true,
      "cfg/rf5": true
    }
  }
}
```

返回数据说明：message：rets对象指明模块恢复的结果。

注意：执行恢复数据成功之后请务必调用api.EpRebootAgt接口重启智慧中心才能生效。


---

← [上一页: 4.5.26 EpMaintOtaTasks 查看或维护智慧中心上的OTA任务列表](ZigBee-4.5.26-EpMaintOtaTasks-查看或维护智慧中心上的OTA任务列表) | [下一页: 4.5.28 EpMaintCartFiles 查看或维护智慧中心上的Cart文件列表](CloudAPI-4.5.28-EpMaintCartFiles-查看或维护智慧中心上的Cart文件列表)

[📋 返回目录](Home)