← [上一页: 3.17.2.获取空调遥控器特性范例](SPOT-3.17.2.获取空调遥控器特性范例) | [下一页: 附录1：电视机遥控器按键列表](SPOT-附录1电视机遥控器按键列表)

---

### 3.17.3.获取电视遥控器特性范例

• 我们假定：

- appkey为APPKEY_XXXXXXXX，实际需要填写真实数据
- apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据
- usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据
- sign为SIGN_XXXXXXXX，实际需要填写真实签名数据

• 请求地址：svrurl+PartialURL，例如：https://api.ilifesmart.com/app/irapi.GetRemoteFeature

• 请求信息：

```json
{
  "id": 957,
  "method": "GetRemoteFeature",
  "params": {
    "category": "tv",
    "brand": "sony",
    "idx": "2327"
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
method:GetRemoteFeature
brand:sony
category:tv
idx:2327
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
    "keys": [
      "POWER",
      "CYCLEWINDOWS",
      "VOLUMEDOWN",
      "VOLUMEUP",
      "CHANNELDOWN",
      "CHANNELUP"
    ],
    "frequency": 38000
  }
}
```

**字段说明：**

keys字段指明该遥控器当前支持的键名称，具体参考附录说明；frequency字段指明红外频率，一般为38000

**提示：**

如果想获取已经创建好的电视遥控器的Feature信息，则可以提供如下参数：{"category":"tv","brand":"sony","agt":"
A3EAAABtAEwQRzxxxxxxxx","ai":"AI_IR_2fbf_1558058966"}，其返回值与上面相同。

**提示：翻转码**

有些遥控器同一按键连续按两次，第一次和第二次发送的码不相同，第三次和第一次的相同，也就是码中某些段根据按键的奇偶数来回切换，这种码定义为翻转码。举个例子：

数字1：a&b(后面是翻转码)  
数字2：c&d(后面是翻转码)  
发送数字11 就是发码ab  
发送数字121 就是发码ad  
发送数字12 就是发码ad  
发送数字212 就是发码cbc  
发送数字111 就是发码aba

注意1：是按照这一套码的按键奇偶次数来算的，&前后翻转。  
注意2：由于我们添加了这种码不知道之前遥控器到底是发的&前，还是&后。所以一开始添加这套码就规定从&前开始翻转。

对于有翻转码的遥控器，我们返回的keys列表里面会列出翻转码，例如1键，若有翻转码，则名称为1_sw，即翻转码的键名称是原先码+"_sw"
。因此若要下发1，2，3 则需要调用irapi.SendKeys("keys":"[\"1\",\"2_sw\",\"3\"]")。

对于有翻转码的遥控器，需要在调用者的App端记录当前按钮下发的次数，每次根据次数奇偶选择是原始码还是翻转码。例如上例，若当前按键次数是11，则下发1，2，3
需要调用irapi.SendKeys("keys":"[\"1_sw\",\"2\",\"3_sw\"]")。

对于没有特定翻转码的遥控器，即使下发了带翻转码的键名称，例如2_sw，若码库里面找不到这个键值则缺省仍然会原始码2这个键值充当2的红外码值。

**提示：如何判断是否存在翻转码？**

通过GetRemoteFeature接口返回的keys集合里面是否包含以"_sw"结尾的键名称，如果有则表示这个键是有翻转码的。


---

← [上一页: 3.17.2.获取空调遥控器特性范例](SPOT-3.17.2.获取空调遥控器特性范例) | [下一页: 附录1：电视机遥控器按键列表](SPOT-附录1电视机遥控器按键列表)

[📋 返回目录](Home)