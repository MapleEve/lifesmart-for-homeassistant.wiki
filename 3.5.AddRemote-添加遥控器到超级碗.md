← [上一页: 3.4.2.范例](SPOT-3.4.2.范例) | [下一页: 接口定义: AddRemote](SPOT-接口定义-AddRemote)

---

## 3.5.AddRemote 添加遥控器到超级碗

### 3.5.1.JSON请求数据格式

### 接口定义: AddRemote

| 类型                  | 定义               | 必须 | 描述                                   |
|:--------------------|:-----------------|:---|:-------------------------------------|
| Interface Name      | AddRemote        |    | 添加遥控器到超级碗                            |
| Partial URL         | irapi.AddRemote  | Y  |                                      |
| Content Type        | application/json | Y  |                                      |
| HTTP Method         | HTTP POST        | Y  |                                      |
| **Request Content** | **system**       |    |                                      |
|                     | &emsp;`ver`      | Y  | 1.0                                  |
|                     | &emsp;`lang`     | Y  | en                                   |
|                     | &emsp;`sign`     | Y  | 签名值                                  |
|                     | &emsp;`userid`   | Y  | User ID                              |
|                     | &emsp;`appkey`   | Y  | appkey                               |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                           |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒         |
|                     | **method**       | Y  | AddRemote                            |
|                     | **params**       |    |                                      |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息     |
|                     | &emsp;`me`       | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息          |
|                     | &emsp;`category` | Y  | 欲添加的遥控器的category，请查看GetCategory的返回消息 |
|                     | &emsp;`brand`    | Y  | 欲添加的遥控器的brand，请查看GetBrands的返回消息      |
|                     | &emsp;`idx`      | Y  | 欲添加的遥控器的idx，请查看GetRemoteIdxs的返回消息    |
|                     | &emsp;`name`     | Y  | 欲添加的遥控器名称                            |
|                     | &emsp;`ext_loc`  | O  | 欲设置的遥控器扩展配置                          |
|                     | **id**           | Y  | 消息id号                                |

### 3.5.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.AddRemote`

• 请求信息：

```json
{
  "id": 957,
  "method": "AddRemote",
  "params": {
    "agt": "_3MAAG1nYTAwMDA",
    "me": "2718",
    "category": "tv",
    "brand": "tcl",
    "idx": "005.irxs",
    "name": "TCLRemote"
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
method:AddRemote, agt:_3MAAG1nYTAwMDA, brand:tcl, category:tv, idx:005.irxs, me:2718, name:TCLRemote, time:1447641115, userid:1111111, usertoken:USERTOKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": "AI_IR_2718_1470028017"
}
```

注意：若执行命令成功也即code等于o，则返回的message信息是创建的遥控器的ID。

### 3.5.1.JSON请求数据格式


---

← [上一页: 3.4.2.范例](SPOT-3.4.2.范例) | [下一页: 接口定义: AddRemote](SPOT-接口定义-AddRemote)

[📋 返回目录](Home)