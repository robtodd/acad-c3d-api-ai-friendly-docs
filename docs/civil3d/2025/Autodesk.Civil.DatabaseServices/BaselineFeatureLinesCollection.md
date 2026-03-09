A collection of multiple feature line collections (BaselineFeatureLines) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesBaselineFeatureLinesCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class BaselineFeatureLinesCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<BaselineFeatureLines>
```

#### VB

```
Public NotInheritable Class BaselineFeatureLinesCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of BaselineFeatureLines)
```

#### C++

```
public ref class BaselineFeatureLinesCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<BaselineFeatureLines^>
```

The BaselineFeatureLinesCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1fe14330-2ad6-29d9-52d6-f03bfc278f98.htm) | Gets the ObjectId of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1680d75d-fccd-7a82-5126-cf59f0bce0d6.htm) | Gets the number of BaselineFeatureLines objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b15a6046-483d-deff-00d3-0f676fa7a4d1.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CodeNames](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/197d99b1-2ff3-8c5f-41dc-bd522fda3459.htm) | Gets a list of code names in the collection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ecb84959-65a2-4394-dfd6-5c3f9236af54.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/65fe83a5-fa95-3ae8-4611-460dc5d182a3.htm) | Implements the method declared in the IEnumerable interface. This method return an enumerator which can be used to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
