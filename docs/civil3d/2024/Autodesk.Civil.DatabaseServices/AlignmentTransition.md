This class represents a transition between two regions in an Alignment.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesAlignmentTransition\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AlignmentTransition : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### VB

```
Public NotInheritable Class AlignmentTransition
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### C++

```
public ref class AlignmentTransition sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

The AlignmentTransition type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [NextRegion](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3b0d4618-3c2b-6010-cfd4-75556c7443d8.htm) | Returns the AlignmentRegion object where the transition ends. |
|  | [PreviousRegion](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/934315a0-6483-da3a-d6f2-aacb3e10e269.htm) | Returns the AlignmentRegion object from which the transition starts. |
|  | [TransitionDescription](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0115e420-7137-ffd8-426c-6a9fb2e03bbd.htm) | Returns a data structure containing parametrical information to describe the transition depending on the TransitionType. |
|  | [TransitionType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/315cf82e-a73a-cbbd-e2cb-ef4b333cdd0b.htm) | Sets or gets the type of the transition. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Slim](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/33bdc580-bfa9-be7b-0262-410a9cd78f60.htm) | This method sets the TransitionType to TransitionType.Linear and sets the length of the transition to 0. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
