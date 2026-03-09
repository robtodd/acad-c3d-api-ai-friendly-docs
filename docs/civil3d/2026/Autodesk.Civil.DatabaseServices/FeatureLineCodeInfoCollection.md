A collection of feature line code information (FeatureLineCodeInfo) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLineCodeInfoCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLineCodeInfoCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineCodeInfo>
```

#### VB

```
Public NotInheritable Class FeatureLineCodeInfoCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of FeatureLineCodeInfo)
```

#### C++

```
public ref class FeatureLineCodeInfoCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<FeatureLineCodeInfo^>
```

The FeatureLineCodeInfoCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b3051a23-a285-0df1-ab85-f9d544c330c6.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7f8cfc20-259f-dfc8-045c-75696a515c50.htm) | Gets the number of FeatureLineCodeInfo objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95c2cdd7-cf4a-a9c5-81b5-3d68e4674ed5.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd6826d1-62d8-d638-f464-a6f4dfcc379d.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CodeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62ee0083-ece4-8eef-b2ad-ebb65b5e6e18.htm) | Gets a list of code names in the collection. |
|  | [GetConnectedFeatureLineCodeInfos](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62389d4c-9702-800c-81dd-7260ef518485.htm) | Gets an array of the connected FeatureLineCodeInfo. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/61c0f383-5255-b2e6-2dbc-6d77ad8b3938.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aeb1ed41-7a37-0a92-16d9-2eee16176247.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
