← [上一页: 3.16.2.范例](SPOT-3.16.2.范例) | [下一页: 3.17.1.JSON请求数据格式](SPOT-3.17.1.JSON请求数据格式)

---

## 3.17.GetRemoteFeature 获取遥控器特性

### 3.17.1.JSON请求数据格式

| Type                | Definition             | Must | Description                                                                            |
|---------------------|------------------------|------|----------------------------------------------------------------------------------------|
| Interface Name      | GetRemoteFeature       |      | 获取遥控器特性。对于空调类遥控器，可以获取其支持的能力，例如是否支持制热，温度设置范围等。对于非空调类遥控器，可以获取其键值集合，例如电视遥控器，其键值有"POWER"等。 |
| Partial URL         | irapi.GetRemoteFeature | Y    |                                                                                        |
| Content Type        | application/json       | Y    |                                                                                        |
| HTTP Method         | HTTP POST              | Y    |                                                                                        |
| **Request Content** | **system**             |      |                                                                                        |
|                     | &emsp;`ver`            | Y    | 1.0                                                                                    |
|                     | &emsp;`lang`           | Y    | en                                                                                     |
|                     | &emsp;`sign`           | Y    | 签名值                                                                                    |
|                     | &emsp;`userid`         | Y    | User ID                                                                                |
|                     | &emsp;`appkey`         | Y    | appkey                                                                                 |
|                     | &emsp;`did`            | O    | (可选)终端唯一id                                                                             |
|                     | &emsp;`time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                           |
|                     | **method**             | Y    | GetRemoteFeature                                                                       |
|                     | **params**             |      |                                                                                        |
|                     | &emsp;`category`       | Y    | 遥控器类别                                                                                  |
|                     | &emsp;`brand`          | Y    | 品牌类别，如果查询已经创建的遥控器，这个参数可以填写空字符串""                                                       |
|                     | &emsp;`idx`            | O    | 遥控器的idx，如果查询码库里的遥控器特性请提供这个参数，否则提供agt与ai参数                                              |
|                     | &emsp;`agt`            | O    | 欲查询超级碗的agt，如果查询已经创建的遥控器请提供这个参数，否则提供idx即可                                               |
|                     | &emsp;`ai`             | O    | 欲查询的遥控器的id，请查看GetRemoteList的返回消息，如果查询已经创建的遥控器请提供这个参数，否则提供idx即可                         |
|                     | **id**                 | Y    | 消息id号                                                                                  |

### 3.17.2.获取空调遥控器特性范例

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
    "category": "ac",
    "brand": "DaiKin",
    "idx": "10502"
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
brand:DaiKin
category:ac
idx:10502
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
    "code_mode": "full",
    "frequency": 38000,
    "ability": [
      {
        "temperature": "18,19,20,21,22,23,24,25,26,27,28,29,30",
        "mode": 0,
        "wind": "0,1,2,3"
      },
      {
        "temperature": "18,19,20,21,22,23,24,25,26,27,28,29,30",
        "mode": 1,
        "wind": "0,1,2,3"
      },
      {
        "mode": 2,
        "wind": "0"
      },
      {
        "temperature": "18,19,20,21,22,23,24,25,26,27,28,29,30",
        "mode": 4,
        "wind": "0,1,2,3"
      },
      {
        "mode": 3,
        "wind": "0,1,2,3"
      }
    ]
  }
}
```

**字段说明：**

code_mode字段指明该空调遥控器的红外码编码模式，其取值有：

- **full** 指明该红外码是全码，每个码包括P_M_T_W(开关_模式_温度_风量)，一个场景发射一个红外码即可。

- **power_independent** 指明该红外码是非全码，POWER_ON/POWER_OFF是单独剥离出来的，举例下发一个如下组合码：{'key':'power','
  power':1,'mode':1,'temp':26,'wind':
  0}实际需要下发两个红外码，第一个是：POWER_ON，第二个是M1_T26_W0。当然调用irapi.SendACKeys方法会自动下发两个红外码，两个红外码之间间隔0.8秒。如果下发如下组合码：{'key':'
  mode','power':1,'mode':1,'temp':26,'wind':0}并且在空调已处于开启的状态下，则仅需要下发一个红外码即可，因为其调整的是空调模式，并没有涉及到POWER，因此仅需要一个红外码M1_T26_W0。

- **power_flip**
  flip与power_independent类似，只是其POWER_ON与POWER_OFF是相同的红外码，因此调POWER_ON两次也会关闭空调，同样调POWER_OFF两次也会开启空调。注意：即使是power_independent类型，也不能保证调用多次POWER_ON不会反转关闭空调。

- **keys** 指示这类空调遥控器不是组合码类型的，即没有P_M_T_W(开关_模式_温度_风量)
  这样的全码，而是每个按键表示一个功能，例如：COOL键表示切换到制冷模式；TEMP_DOWN/TEMP_UP键表示调低/调高温度；这类空调遥控器与电视机类型遥控器类似，不能直接设置到某一个模式，如设定到"
  开_制冷_26摄氏度_风量自动"
  ，而必须通过遥控器按键逐步一个个设置。对于keys类型的空调遥控器，返回的数据面将会包含keys属性，里面列举所持的按键键名称。例如："
  code": 0,"message":{"code_mode": "keys","
  keys":["SWING","TEMP_DOWN","TEMP_UP","AUX_HEAT","TIMER","HEAT","UD_WIND","MODE_SWING","WIND_SPEED","COOL","DIGITAL_STREAM","POWER","ENERGY_SAVE","DRY","AIR_PURIFYING"],"
  frequency": 37910}

ability字段指明该遥控器能力，有如下属性：

- **mode** 指明当前支持的一个模式，例如1为制冷，4为制热，若不支持某模式则ability数组里面将不会出现这个模式
- **temperature** 指明该模式下支持的温度选择，为字符串类型，各个温度用逗号分隔，若不支持设定温度，则该值为空，例如除湿模式下没有温度设置
- **wind** 指明该模式下支持的风量选择，为字符串类型，各个风量用逗号分隔，若不支持设定风量，则该值为空

注意：若是code_mode为"keys"类别的空调不存在ability字段。

keys字段指明空调支持的键名称，只有code_mode为"keys"类别的空调才有该字段，例如："
keys":["POWER","TEMP_DOWN","TEMP_UP","COOL","HEAT",...]

**提示：如何获取已经创建好的空调遥控器的Feature？**

如果想获取已经创建好的空调遥控器的Feature信息，则可以提供如下参数：{"category":"ac","brand":"DaiKin","agt":"
A3EAAABtAEwQRzxxxxxxxx","ai":"AI_IR_2fbf_1558058988"}，其返回值与上面相同。

**提示：code_mode为"keys"类别的空调遥控器如何使用？**

code_mode为"keys"
类别的空调遥控器使用方式与其它非空调类设备，例如电视机、机顶盒相似。发射红外码需要调用irapi.SendKeys方法，category参数填写"
ac"，keys参数填写相应的键，例如："keys":"[\"POWER\",\"COOL\"]"，指明发送开关与制冷红外码。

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

← [上一页: 3.16.2.范例](SPOT-3.16.2.范例) | [下一页: 3.17.1.JSON请求数据格式](SPOT-3.17.1.JSON请求数据格式)

[📋 返回目录](Home)