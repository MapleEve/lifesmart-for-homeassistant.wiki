← [上一页: 3.3.2.范例](SPOT-3.3.2.范例) | [下一页: 接口定义: GetRemoteList](SPOT-接口定义-GetRemoteList)

---

## 3.4.GetRemoteList 获取超级碗上的遥控器列表

### 3.4.1.JSON请求数据格式

### 接口定义: GetRemoteList

| 类型                  | 定义                  | 必须 | 描述                               |
|:--------------------|:--------------------|:---|:---------------------------------|
| Interface Name      | GetRemoteList       |    | 获取超级碗上的遥控器列表                     |
| Partial URL         | irapi.GetRemoteList | Y  |                                  |
| Content Type        | application/json    | Y  |                                  |
| HTTP Method         | HTTP POST           | Y  |                                  |
| **Request Content** | **system**          |    |                                  |
|                     | &emsp;`ver`         | Y  | 1.0                              |
|                     | &emsp;`lang`        | Y  | en                               |
|                     | &emsp;`sign`        | Y  | 签名值                              |
|                     | &emsp;`userid`      | Y  | User ID                          |
|                     | &emsp;`appkey`      | Y  | appkey                           |
|                     | &emsp;`did`         | O  | (可选)终端唯一id                       |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒     |
|                     | **method**          | Y  | GetRemoteList                    |
|                     | **params**          |    |                                  |
|                     | &emsp;`agt`         | Y  | 欲查询的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | **id**              | Y  | 消息id号                            |

### 3.4.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetRemoteList`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemoteList",
  "params": {
    "agt": "_3MAAG1nYTAwMDA"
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

• 签名原始字符串：

```
method:GetRemoteList, agt:_3MAAG1nYTAwMDA, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "AI_IR_2718_1470020360": {
      "category": "box",
      "brand": "apple",
      "name": "Apple Box RC",
      "ts": 1470020360
    },
    "AI_IR_2718_1470020405": {
      "category": "tv",
      "brand": "tcl",
      "name": "TCL Remote",
      "ts": 1470020405
    },
    "AI_IR_2718_1470027934": {
      "category": "tv",
      "brand": "tcl",
      "name": "TCL Remote",
      "ts": 1470027934,
      "ext_loc": "{\"key\":\"Ls\",\"location\":\"HangZhou\"}"
    }
  }
}
```

提示：若存在ext_loc属性则将返回ext_loc属性值。

### 3.4.1.JSON请求数据格式


---

← [上一页: 3.3.2.范例](SPOT-3.3.2.范例) | [下一页: 接口定义: GetRemoteList](SPOT-接口定义-GetRemoteList)

[📋 返回目录](Home)