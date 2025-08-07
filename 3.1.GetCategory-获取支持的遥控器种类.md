← [上一页: 3.LifeSmart遥控器API介绍](3.LifeSmart遥控器API介绍) | [下一页: 接口定义: GetCategory](SPOT-接口定义-GetCategory)

---

## 3.1.GetCategory 获取支持的遥控器种类

### 3.1.1.JSON请求数据格式

### 接口定义: GetCategory

| 类型                  | 定义                | 必须 | 描述                                                            |
|:--------------------|:------------------|:---|:--------------------------------------------------------------|
| Interface Name      | GetCategory       |    | 获取支持的遥控器种类                                                    |
| Partial URL         | irapi.GetCategory | Y  |                                                               |
| Content Type        | application/json  | Y  |                                                               |
| HTTP Method         | HTTP POST         | Y  |                                                               |
| **Request Content** | **system**        |    |                                                               |
|                     | &emsp;`ver`       | Y  | 1.0                                                           |
|                     | &emsp;`lang`      | Y  | en                                                            |
|                     | &emsp;`sign`      | Y  | 签名值                                                           |
|                     | &emsp;`userid`    | Y  | 该接口不涉及用户操作, 这里的userid为固定值"10001", 签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`    | Y  | appkey                                                        |
|                     | &emsp;`did`       | O  | (可选)终端唯一id                                                    |
|                     | &emsp;`time`      | Y  | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                                |
|                     | **method**        | Y  | GetCategory                                                   |
|                     | **id**            | Y  | 消息id号                                                         |

### 3.1.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_xXXXXXXX, 实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.Getcategory`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetCategory",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "10001",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447641115,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

• 签名原始字符串：

```
method:GetCategory, time:1447641115, userid:10001, usertoken:10001, appkey:APPKEY_xxxxxxxX, apptoken:APPTOKEN_xxxxxxxX
```

回复信息：   
`{ "id": 957, "code": 0, "message":["ac","acl","box","stb","tv",…]`

### 提示：类型说明

ac:空调；  
acl:空气净化器；  
box:网络盒子；  
dvd:录像机；  
fan:风扇；  
stb:机顶盒；  
tv:电视机；

### 3.1.1.JSON请求数据格式


---

← [上一页: 3.LifeSmart遥控器API介绍](3.LifeSmart遥控器API介绍) | [下一页: 接口定义: GetCategory](SPOT-接口定义-GetCategory)

[📋 返回目录](Home)