← [上一页: 接口定义: GetBrands](SPOT-接口定义-GetBrands) | [下一页: 3.3.GetRemoteIdxs 获取相应的遥控器索引列表](3.3.GetRemoteIdxs-获取相应的遥控器索引列表)

---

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


---

← [上一页: 接口定义: GetBrands](SPOT-接口定义-GetBrands) | [下一页: 3.3.GetRemoteIdxs 获取相应的遥控器索引列表](3.3.GetRemoteIdxs-获取相应的遥控器索引列表)

[📋 返回目录](Home)