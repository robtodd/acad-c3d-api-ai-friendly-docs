The Alignment DesignSpeed class. Specifies a single design speed used for criteria-based Alignment design.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class DesignSpeed : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### Visual Basic

```
Public Class DesignSpeed _
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### Visual C++

```
public ref class DesignSpeed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

## Examples

CopyC#

```
1// Starting at station 0 + 00.00
2DesignSpeed myDesignSpeed = myAlignment.DesignSpeeds.Add(0, 45);
3myDesignSpeed.Comment = "Straigtaway";
4// Starting at station 4 + 30.00
5myDesignSpeed = myAlignment.DesignSpeeds.Add(430, 30);
6myDesignSpeed.Comment = "Start of curve";
7// Starting at station 14 + 27.131 to the end
8myDesignSpeed = myAlignment.DesignSpeeds.Add(1427.131, 35);
9myDesignSpeed.Comment = "End of curve";
```

## Inheritance Hierarchy

System.Object\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServices.DesignSpeed\

## See Also

[DesignSpeed Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/a583ac82-8775-4462-97e5-ae878f264ca8.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
