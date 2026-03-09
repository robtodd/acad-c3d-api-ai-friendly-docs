The Alignment DesignSpeed class. Specifies a single design speed used for criteria-based Alignment design.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesDesignSpeed\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class DesignSpeed : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### VB

```
Public Class DesignSpeed
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### C++

```
public ref class DesignSpeed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

The DesignSpeed type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Comment](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/9a0f59b7-cb0d-7fd5-72e3-67157f96e852.htm) | Gets and sets the DesignSpeed comment. |
|  | [SpeedNumber](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5bb5109d-6b13-37ff-6383-3e5745771c95.htm) | Gets the DesignSpeed number. |
|  | [Station](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/50694c9f-9b9c-e7e0-4b78-d05659fe8b02.htm) | Gets and sets the DesignSpeed Station. |
|  | [Value](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/43fb744c-49eb-d8de-c490-baedf732d3c9.htm) | Gets and sets the DesignSpeed value. |

## Example

####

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

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
