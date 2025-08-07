← [上一页: 提示：类型说明](SPOT-提示类型说明) | [下一页: 接口定义: GetBrands](SPOT-接口定义-GetBrands)

---

## 3.2.GetBrands 获取相应种类的遥控器品牌列表

### 3.2.1.JSON请求数据格式

### 接口定义: GetBrands

| 类型                  | 定义               | 必须 | 描述                                                            |
|:--------------------|:-----------------|:---|:--------------------------------------------------------------|
| Interface Name      | GetBrands        |    | 获取相应种类的遥控器品牌列表                                                |
| Partial URL         | irapi.GetBrands  | Y  |                                                               |
| Content Type        | application/json | Y  |                                                               |
| HTTP Method         | HTTP POST        | Y  |                                                               |
| **Request Content** | **system**       |    |                                                               |
|                     | &emsp;`ver`      | Y  | 1.0                                                           |
|                     | &emsp;`lang`     | Y  | en                                                            |
|                     | &emsp;`sign`     | Y  | 签名值                                                           |
|                     | &emsp;`userid`   | Y  | 该接口不涉及用户操作, 这里的userid为固定值"10001", 签名时用到的usertoken也为固定值"10001" |
|                     | &emsp;`appkey`   | Y  | appkey                                                        |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                                    |
|                     | &emsp;`time`     | Y  | UTC时间戳, 自1970年1月1日起计算的时间, 单位为秒                                |
|                     | **method**       | Y  | GetBrands                                                     |
|                     | **params**       |    |                                                               |
|                     | &emsp;`category` | Y  | 遥控器的category，请查看GetCategory的返回消息说明                            |
|                     | **id**           | Y  | 消息id号                                                         |

### 3.2.2.范例

• 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

• 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/irapi.GetBrands`

• 请求信息：

```json
{
  "id": 957,
  "method": "GetBrands",
  "params": {
    "category": "tv"
  },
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
method:GetBrands, category:tv, time:1447641115, userid:10001, usertoken:10001, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：   
`{ "id": 957, "code": 0, "message": { "data":{"tcl":2,"飞歌":3,"bosch":1,"东新宝":4,"ELCo":2,...}, "params":{"category":"tv"} } }`

提示：返回数据data格式为：

"data":{"brand":num,"brand":num,"brand":num, …},"params": {.}  
num表示该brand(品牌）下有num个遥控器；  
params返回的是用户输入参数；  
例如："tcl"：2表示tcl品牌下有2个遥控器，  
"category"："tv"表示用户输入的参数是查询电视机遥控器。

### 3.2.1.JSON请求数据格式


---

← [上一页: 提示：类型说明](SPOT-提示类型说明) | [下一页: 接口定义: GetBrands](SPOT-接口定义-GetBrands)

[📋 返回目录](Home)