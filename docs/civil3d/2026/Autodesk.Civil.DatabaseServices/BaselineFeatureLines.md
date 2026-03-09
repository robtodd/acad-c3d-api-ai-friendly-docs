A collection of multiple feature line collections (FeatureLinesCol) associated with a particular baseline or offset baseline.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaselineFeatureLines\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class BaselineFeatureLines : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### VB

```
Public NotInheritable Class BaselineFeatureLines
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

#### C++

```
public ref class BaselineFeatureLines sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
```

The BaselineFeatureLines type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/73f5d1d6-cbaf-cb8f-7843-07310e048b5b.htm) | Gets the ObjectId of the parent Corridor. |
|  | [FeatureLineCollectionMap](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4ade696b-b515-67b3-0617-a06a652ddedc.htm) | Gets the collection of feature lines (FeatureLinesCollection). |
|  | [HardcodedOffsetBaselineName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8f7a2c32-eeab-768c-c5a0-6cb7729894f5.htm) | Gets the hardcoded offset baseline name. |
|  | [IsMainBaseline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f8892de6-f846-c30c-59a3-c2e84bef5fbb.htm) | Returns True if this is a main baseline. |
|  | [OffsetAlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b2b9c1f7-2eec-c4c2-a6d3-841b434ae3df.htm) | Gets the ObjectId for the offset alignment. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CodeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/402d4e2a-73a1-0c4d-114f-d439eb0e2271.htm) | Gets a list of code names in the collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
