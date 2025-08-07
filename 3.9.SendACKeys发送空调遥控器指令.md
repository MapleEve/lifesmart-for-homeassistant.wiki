← [上一页: 3.8.2.范例](SPOT-3.8.2.范例) | [下一页: 接口定义: SendACKeys](SPOT-接口定义-SendACKeys)

---

## 3.9.SendACKeys发送空调遥控器指令

### 3.9.1.JSON请求数据格式

### 接口定义: SendACKeys

| 类型                  | 定义                | 必须 | 描述                                                                                                                                           |
|:--------------------|:------------------|:---|:---------------------------------------------------------------------------------------------------------------------------------------------|
| Interface Name      | SendACKeys        |    | 发送空调遥控器指令                                                                                                                                    |
| Partial URL         | irapi.SendACKeys  | Y  |                                                                                                                                              |
| Content Type        | application/json  | Y  |                                                                                                                                              |
| HTTP Method         | HTTP POST         | Y  |                                                                                                                                              |
| **Request Content** | **system**        |    |                                                                                                                                              |
|                     | &emsp;`ver`       | Y  | 1.0                                                                                                                                          |
|                     | &emsp;`lang`      | Y  | en                                                                                                                                           |
|                     | &emsp;`sign`      | Y  | 签名值                                                                                                                                          |
|                     | &emsp;`userid`    | Y  | User ID                                                                                                                                      |
|                     | &emsp;`appkey`    | Y  | appkey                                                                                                                                       |
|                     | &emsp;`did`       | O  | (可选)终端唯一id                                                                                                                                   |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                                                                 |
|                     | **method**        | Y  | SendACKeys                                                                                                                                   |
|                     | **params**        |    |                                                                                                                                              |
|                     | &emsp;`agt`       | Y  | 超级碗的agt，请查看EpGetAllAgts的返回消息                                                                                                                 |
|                     | &emsp;`me`        | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息                                                                                                                  |
|                     | &emsp;`category`  | Y  | 欲操作的遥控器的category，请查看GetCategory的返回消息                                                                                                         |
|                     | &emsp;`brand`     | Y  | 欲操作的遥控器的brand，请查看GetBrands的返回消息                                                                                                              |
|                     | &emsp;`idx`       | O  | 欲操作的遥控器的idx，请查看GetRemoteIdxs的返回消息                                                                                                            |
|                     | &emsp;`ai`        | O  | 欲操作的遥控器的id（超级碗已经建好的），请查看GetRemoteList的返回消息                                                                                                   |
|                     | &emsp;`key`       | Y  | 当前键值操作方式：power:电源开关, mode:模式切换, temp:温度变化, wind:风速变化, swing:风向变化                                                                             |
|                     | &emsp;`keyDetail` | O  | 空调下发一般是全码下发，红外码会包含开关、模式、温度、风速等。但存在一些空调码库，其开关与温度、模式等设置是分离的，这个时候在power为1，key为"power"的情况下，设置keyDetail为"POWER_ONLY"可以只开启空调而不设置温度、风速等。注意：这个属性区分码库 |
|                     | &emsp;`power`     | Y  | 开关(2) 1=开；0=关                                                                                                                                |
|                     | &emsp;`mode`      | Y  | 运转模式(5) 0=自动 1=制冷 2=除湿 3=送风 4=制热                                                                                                             |
|                     | &emsp;`temp`      | Y  | 温度(15)16-30度                                                                                                                                 |
|                     | &emsp;`wind`      | Y  | 风速(4) 0=自动 1=风速1 2=风速2 3=风速3                                                                                                                 |
|                     | &emsp;`swing`     | Y  | 风向(5) 0=自动 1=风向1 2=风向2 3=风向3 4=风向4                                                                                                           |
|                     | **id**            | Y  | 消息id号                                                                                                                                        |

### 3.9.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.SendACKeys`

• 请求信息：

```json
{
  "id": 957,
  "method": "SendACKeys",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "ac",
    "brand": "aux",
    "idx": "33.irxs",
    "key": "power",
    "power": 1,
    "mode": 1,
    "temp": 25,
    "wind": 3,
    "swing": 0
  },
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

若存在"ai"参数，则params为如下：

```json
{
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "ac",
    "brand": "aux",
    "ai": "AI_IR_2713_1477029095",
    "key": "power",
    "power": 1,
    "mode": 1,
    "temp": 25,
    "wind": 3,
    "swing": 0
  }
}
```

• 签名原始字符串：

若采用idx方式：

```
method:SendACKeys, agt:_3MAAG1nYTAwMDA, brand:aux, category:ac, idx:33.irxs, key:power, me:2718, mode:1, power:1, swing:0, temp:25, wind:3, time:1470026010, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

若采用ai方式：

```
method:SendACKeys, agt:_3MAAG1nYTAwMDA, ai:AI_IR_2713_1477029095, brand:aux, category:ac, key:power, me:2718, mode:1, power:1, swing:0, temp:25, wind:3, time:1470026010, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "ok"
}
```

### 3.9.1.JSON请求数据格式


---

← [上一页: 3.8.2.范例](SPOT-3.8.2.范例) | [下一页: 接口定义: SendACKeys](SPOT-接口定义-SendACKeys)

[📋 返回目录](Home)