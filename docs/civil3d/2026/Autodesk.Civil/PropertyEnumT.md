Property template for enumerations.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      TreeOidWrapper\
        [Autodesk.CivilProperty<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)\
          Autodesk.CivilPropertyEnumT\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PropertyEnum<T> : Property<int,int,Autodesk::Civil::CastOp<int,int> >
where T : struct, new()
```

#### VB

```
Public Class PropertyEnum(Of T As {Structure, New})
	Inherits Property<int,int,Autodesk::Civil::CastOp<int,int> >
```

#### C++

```
generic<typename T>
where T : value class, gcnew()
public ref class PropertyEnum : public Property<int,int,Autodesk::Civil::CastOp<int,int> >
```

#### Type Parameters

T

The PropertyEnumT type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [IsOverridable](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3aa36d0-eada-a39c-b479-7d7496ae4298.htm) | (Inherited from [Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)) |
|  | [Locked](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d51144ce-1331-ba90-b6c9-554cbddecf48.htm) | (Inherited from [Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)) |
|  | [Overridden](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/34e4043f-b3ad-f290-eeea-dad1b1fd60cc.htm) | (Inherited from [Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)) |
|  | [Value](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e9d4e93-e708-f653-088a-c270e427e618.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [InternalGetValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9031adad-deb6-9ef8-a63c-7f8c16fb0e02.htm) | (Inherited from [Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)) |
|  | [InternalSetValue](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03cc2df5-a482-617b-d6bc-4c3fa1df55e7.htm) | (Inherited from [Property<int,int,Autodesk::Civil::CastOp<int,int> >](Property_int_int_Autodesk.Civil.CastOp_int_int.md)) |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
