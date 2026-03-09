This class represents a collection of AlignmentTransition objects, and its returned by the Transitions property of the OffsetAlignmentInfo object.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesAlignmentTransitionCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AlignmentTransitionCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentTransition>
```

#### VB

```
Public NotInheritable Class AlignmentTransitionCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
	Implements IEnumerable(Of AlignmentTransition)
```

#### C++

```
public ref class AlignmentTransitionCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<AlignmentTransition^>
```

The AlignmentTransitionCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a913b052-1be6-df7d-f170-ba42677de355.htm) | Gets the number of AlignmentTransition objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8fdf6cd1-156e-2f33-ab58-772388242e4b.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/555f0a69-48ad-62ed-6b20-3aa16f4cc99e.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e5adad87-d701-6e61-d440-6619650414a7.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
