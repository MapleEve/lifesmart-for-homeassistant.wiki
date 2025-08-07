← [上一页: 3.6.2.范例](SPOT-3.6.2.范例) | [下一页: 接口定义: SetRemoteName](SPOT-接口定义-SetRemoteName)

---

## 3.7.SetRemoteName 修改超级碗上遥控器的名称

### 3.7.1.JSON请求数据格式

### 接口定义: SetRemoteName

| 类型                  | 定义                  | 必须 | 描述                               |
|:--------------------|:--------------------|:---|:---------------------------------|
| Interface Name      | SetRemoteName       |    | 修改超级碗上遥控器的名称                     |
| Partial URL         | irapi.SetRemoteName | Y  |                                  |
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
|                     | **method**          | Y  | SetRemoteName                    |
|                     | **params**          |    |                                  |
|                     | &emsp;`agt`         | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息 |
|                     | &emsp;`id`          | Y  | 欲设置的遥控器的id，请查看GetRemoteList的返回消息 |
|                     | &emsp;`name`        | Y  | 需设置的遥控器的名称                       |
|                     | **id**              | Y  | 消息id号                            |

### 3.7.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_xXxXXXXX, 实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.SetRemoteName`

• 请求信息：

```json
{
  "id": 957,
  "method": "SetRemoteName",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "id": "AI_IR_2718_1470028017",
    "name": "REMOTE_CONTROLLER"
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
method:SetRemoteName, agt:_3MAAG1nYTAwMDA, id:AI_IR_2718_1470028017, name:REMOTE_CONTROLLER, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "success"
}
```

提示：如何修改遥控器的ext_loc属性？

SetRemoteName接口支持修改遥控器的ext_loc属性的值。若需要修改遥控器ext_loc值，请指明 `{agt,id,ext_loc}` 属性；
例如 `{agt="_3MAAG1nYTAwMDA",id="AI_IR_2718_1470028017", ext_loc="{\"key\": \"LS\", \"location\": \"HangZhou\"}"}`
说明要把遥控器的ext_loc属性修改为 `"{\"key\": \"LS\", \"location\": \"HangZhou\"}"`;
注意：ext_loc属性可以与name属性一起修改，同时指明它们的值即可。

### 3.7.1.JSON请求数据格式


---

← [上一页: 3.6.2.范例](SPOT-3.6.2.范例) | [下一页: 接口定义: SetRemoteName](SPOT-接口定义-SetRemoteName)

[📋 返回目录](Home)