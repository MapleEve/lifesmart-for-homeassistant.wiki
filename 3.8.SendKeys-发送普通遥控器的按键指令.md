← [上一页: 3.7.2.范例](SPOT-3.7.2.范例) | [下一页: 接口定义: SendKeys](SPOT-接口定义-SendKeys)

---

## 3.8.SendKeys 发送普通遥控器的按键指令

### 3.8.1.JSON请求数据格式

### 接口定义: SendKeys

| 类型                  | 定义               | 必须 | 描述                                         |
|:--------------------|:-----------------|:---|:-------------------------------------------|
| Interface Name      | SendKeys         |    | 发送普通遥控器的按键指令                               |
| Partial URL         | irapi.SendKeys   | Y  |                                            |
| Content Type        | application/json | Y  |                                            |
| HTTP Method         | HTTP POST        | Y  |                                            |
| **Request Content** | **system**       |    |                                            |
|                     | &emsp;`ver`      | Y  | 1.0                                        |
|                     | &emsp;`lang`     | Y  | en                                         |
|                     | &emsp;`sign`     | Y  | 签名值                                        |
|                     | &emsp;`userid`   | Y  | User ID                                    |
|                     | &emsp;`appkey`   | Y  | appkey                                     |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                 |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒               |
|                     | **method**       | Y  | SendKeys                                   |
|                     | **params**       |    |                                            |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息           |
|                     | &emsp;`me`       | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息                |
|                     | &emsp;`category` | Y  | 欲操作的遥控器的category，请查看GetCategory的返回消息       |
|                     | &emsp;`brand`    | Y  | 欲操作的遥控器的brand，请查看GetBrands的返回消息            |
|                     | &emsp;`idx`      | O  | 欲操作的遥控器的idx，请查看GetRemoteIdxs的返回消息          |
|                     | &emsp;`ai`       | O  | 欲操作的遥控器的id（超级碗已经建好的），请查看GetRemoteList的返回消息 |
|                     | &emsp;`keys`     | Y  | 相应遥控器的键值，需要列表转化成JSON格式字符串赋值给keys，并参加签名     |
|                     | **id**           | Y  | 消息id号                                      |

### 【Notes】

• keys：可填入多个键值

例如："keys"："[\"POWER\"，\"1\"，\"2\",\"3\"]"表示将向超级碗发送"POWER"，"1"，"2"，"3"四个按键

### • idx和ai:

存在ai参数时通过现有遥控器发送键值，不存在ai参数发送idx代表通用库发送键值，两者必须要有一个存在。

格式如：  
"idx": "005.irxs"  
"ai"： "AI_IR_2713_1477029095"

### 3.8.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据;  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.SendKeys`

• 请求信息：

```json
{
  "id": 957,
  "method": "SendKeys",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "tv",
    "brand": "tcl",
    "idx": "005.irxs",
    "keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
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
    "category": "tv",
    "brand": "tcl",
    "ai": "AI_IR_2713_1477029095",
    "keys": "[\"POWER\",\"1\",\"2\",\"3\"]"
  }
}
```

• 签名原始字符串：

若采用idx方式：

```
method:SendKeys, agt:_3MAAG1nYTAwMDA, brand:tcl, category:tv, idx:005.irxs, keys:["POWER", "1", "2", "3"], me:2718, time:1470023215, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

若采用ai方式：

```
method:SendKeys, agt:_3MAAG1nYTAwMDA, ai:AI_IR_2713_1477029095, brand:tcl, category:tv, keys:["POWER", "1", "2", "3"], me:2718, time:1470023215, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "ok"
}
```

### 3.8.1.JSON请求数据格式


---

← [上一页: 3.7.2.范例](SPOT-3.7.2.范例) | [下一页: 接口定义: SendKeys](SPOT-接口定义-SendKeys)

[📋 返回目录](Home)