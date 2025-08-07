← [上一页: 3.15.1.JSON请求数据格式](SPOT-3.15.1.JSON请求数据格式) | [下一页: 3.16.GetACRemoteState 获取空调遥控器当前设置](3.16.GetACRemoteState-获取空调遥控器当前设置)

---

### 3.15.2.范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.GetRemote

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemote",
  "params": {
    "agt": "A3EAAABtAEwQRzxxxxxxxx",
    "ai": "AI_IR_2d14_1537154656",
    "needKeys": 2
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
method:GetRemote
agt:A3EAAABtAEwQRzxxxxxxxx
ai:AI_IR_2d14_1537154656
needKeys:2
time:1447641115
userid:1111111
usertoken:USERTOKEN_xxxxxxxx
appkey:APPKEY_xxxxxxxx
apptoken:APPTOKEN_xxxxxxxx
```

• 回复信息：

```json
{
  "code": 0,
  "id": 957,
  "message": {
    "name": "电视遥控器",
    "category": "tv",
    "brand": "lg",
    "ts": 1537175081,
    "keys": [
      "POWER",
      "MUTE"
    ],
    "codes": {
      "POWER": {
        "type": 1,
        "duty": 3,
        "data": "7F5F01556C03605854016_IR_DATA",
        "name": "NAME"
      },
      "MUTE": {
        "type": 1,
        "duty": 3,
        "data": "7F5F01556C03605854016_IR_DATA"
      }
    }
  }
}
```

**提示：**若存在ext_loc属性则将返回ext_loc属性值。


---

← [上一页: 3.15.1.JSON请求数据格式](SPOT-3.15.1.JSON请求数据格式) | [下一页: 3.16.GetACRemoteState 获取空调遥控器当前设置](3.16.GetACRemoteState-获取空调遥控器当前设置)

[📋 返回目录](Home)