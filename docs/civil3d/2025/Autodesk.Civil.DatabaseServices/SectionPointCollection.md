The collection of geometry point of the section object.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]\
    Autodesk.Civil.DatabaseServicesSectionPointCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class SectionPointCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbSection>],
	IEnumerable<SectionPoint>
```

#### VB

```
Public Class SectionPointCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbSection>]
	Implements IEnumerable(Of SectionPoint)
```

#### C++

```
public ref class SectionPointCollection : public [T:Autodesk.Civil.CivilWrapper<AeccDbSection>],
	IEnumerable<SectionPoint^>
```

The SectionPointCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2c0645c6-e3c9-8771-b458-b0fcb782e837.htm) | Gets the number of SectionPoint objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/036b704d-c33f-acff-5ce8-639600785c6a.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/19cbd058-71ea-d6c8-3672-44462f929ac9.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/498a428d-ab43-4de6-0238-e7ce91c13e93.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
