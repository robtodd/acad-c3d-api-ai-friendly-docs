Pattern for part of a corridor cross section, representing a particular portion of a roadway.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      Autodesk.Civil.DatabaseServicesSubassembly\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class Subassembly : GeoEntity
```

#### VB

```
Public NotInheritable Class Subassembly
	Inherits GeoEntity
```

#### C++

```
public ref class Subassembly sealed : public GeoEntity
```

The Subassembly type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [AssemblyId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/007df8cd-aa8a-0e69-4ca8-ac1a5ac05579.htm) | Gets the ID of the Assembly this Subassembly belongs to. |
|  | [AttachedToOffsetAssembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1c26b46d-e473-14cc-a389-c72fa3cd75f3.htm) | Gets a bool value that specifies whether the subassembly is attached to a offset assembly or a main assembly. |
|  | [CodeSetStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3e32c229-37ec-1c80-8cfd-afa0a292b3be.htm) | Gets or sets the code set style name. |
|  | [DefaultLoopInLayoutMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/07deeea0-5937-cca4-8c2c-0a348feb8428.htm) | Gets or sets a flag indicating if the first or last point in the subassembly is used as the loop point in layout mode. |
|  | [DefaultLoopOffsetInLayoutMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6d553108-dd62-ef03-0319-cb61c08dc110.htm) | Gets or sets the default loop point offset distance for subassembly in layout mode. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [GeometryGenerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8458c5be-96ef-1e5c-1171-35c44cd936ec.htm) | Gets or sets the SubassemblyGenerator object that controls how the Subassembly geometry is generated. |
|  | [HasParentAssembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/15597e6e-8717-358b-eaa9-c30856b672eb.htm) | Returns true if this Subassembly has a parent Assembly. |
|  | [HasSide](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57296305-0dcf-7c55-45af-9d399d230881.htm) | Gets the value indicates whether this subassembly has side property. |
|  | [HelpCommand](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4b04333-8088-0e1a-6897-46d8a1acf007.htm) | Gets or sets the command to invoke the Subassembly help. |
|  | [HelpData](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/03c6374d-6ff2-0c42-c63f-87b01a20a247.htm) | Gets or sets help data for the Subassembly. |
|  | [HelpFile](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b08d77c8-b951-55cd-ecf3-4fa130b692a6.htm) | Gets or sets the file name of the Subassembly help file. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsDynamic](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8f1e1949-3478-efb8-d4d6-cbf09bd3ac73.htm) | Returns true if the subassembly dynamically computes its state. |
|  | [IsFromSubassemblyComposer](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8d72259f-d247-cc3d-80ab-08d3d38323d7.htm) | Gets the value indicates whether this subassembly is from subassembly composer. |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Links](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe91afe9-1312-0fcd-405d-51ab2f6d8d5f.htm) | Gets the Links collection. |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [OffsetAssemblyName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28f0a55d-09a1-72d5-da79-3f6ab5341ca0.htm) | Gets the name of the OffsetAssembly to which the subassembly is attached. |
|  | [OffsetToAssembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9ca31d9-73e3-f873-4c74-1f5152c8121f.htm) | Gets or sets a vector value that specifies the offset to the assembly it belongs to in layout mode. |
|  | [OffsetToBaseline](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9075909f-b62d-dc18-b205-f9a0b9a7b573.htm) | **Obsolete.**  Gets a vector value that specifies the offset to the assembly or offset assembly it attached in layout mode. |
|  | [OffsetToParentAssembly](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5a41e441-c448-89fc-f8ce-80243642180c.htm) | Gets or sets a vector value that specifies the offset to the parent assembly it attached. |
|  | [Origin](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8eb04c3d-b519-68fd-4cd3-c112a354304d.htm) | Gets or sets the origin of a subassembly. |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f22b0084-7c0c-303e-ea32-f91b2c59ea9d.htm) | Gets the Boolean parameters collection. |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a28cd835-85de-0be1-9320-69324ba638e3.htm) | Gets the Double parameters collection. |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fca06951-fc80-676e-718e-83509c2f9ade.htm) | Gets the Long parameters collection. |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/928b5f75-95ea-0877-7d54-b5a568afabdc.htm) | Gets the String parameters collection. |
|  | [PointIndexHookTo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/54022806-9f71-7c28-8bac-8eb549f4854b.htm) | Gets or sets the index of the Point the Subassembly hooked to. |
|  | [Points](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/da49768c-3287-bd96-cc9a-2df6dfca7272.htm) | Gets the Points collection. |
|  | [ResourceModule](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/91d72622-e87c-55ac-2548-8230e4a1fe5a.htm) | Gets or sets the Subassembly resource module file. |
|  | [Shapes](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cc635834-75ca-ed5d-784e-2d80e725cfed.htm) | Gets the Shapes collection. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Side](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef4ab954-8cff-8ce7-f91d-fcacd8f0d998.htm) | Gets or sets the value indicates which side this subassembly should be located. |
|  | [Status](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/457ca923-49e7-17df-f6fa-d76fe4e731a7.htm) | Gets the current status of the file pointed by SubassemblyGenerator.ProjectOrAssemblyName. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm) | Gets or sets the Entity object's style Id.  (Inherited from [Entity](Entity.md)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4029412e-d19f-358f-be7f-8abbe74084df.htm) | The name of the Subassembly style.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |
|  | [SubassemblyHookTo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/620cbd64-18e1-5d69-3bf1-72f1057ba3c4.htm) | Gets the object id of the Subassembly which it hook to |
|  | [UseEmbeddedProject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/922820a2-28ab-77d0-b6a8-619d64fb7d7f.htm) | Gets or sets whether the Subassembly uses macros in embedded projects. |
|  | [Version](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1bbdc571-6a19-aeb2-fec7-73646b24449e.htm) | Gets Version information of the Subassembly |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [EraseAllParams](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4c51805a-56e7-d8b7-3743-10db73e7617f.htm) | Erases all the subassembly's script parameters. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |
|  | [GetResourceString(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5f21e890-1f68-3d21-9356-daa1e71e3251.htm) | Converts a resource id (string) to a resource string from the current subassembly's resource module. |
|  | [GetResourceString(UInt32)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88e48c7b-e273-eccf-4e9e-fe7e7fec55e0.htm) | Converts a resource id (numeric) to a resource string from the current subassembly's resource module. |
|  | [Run](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2328eef8-a96c-a803-91e5-89417f409a31.htm) | Runs the callback function associated with the Subassembly. |
|  | [ShowHelp](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fc97f328-533f-e688-ab07-e487393dba82.htm) | Shows the help information associated with a subassembly. |

## Remarks

Subassemblies are the basic building blocks of a corridor design. A subassembly is an AutoCAD drawing object (AECCSubassembly) that defines
the geometry of a component used in a corridor section. A subassembly consists of a series of shapes, links, and points.
Through the tool palette and tool catalogues, Autodesk Civil 3D provides preconfigured subassemblies for components such as
carriageways, kerbs, batter slopes and ditches. These subassemblies are defined by a set of points, links, and optionally
closed areas referred to as shapes.
The subassemblies provided with Autodesk Civil 3D have built-in intelligent behavior. They can automatically adapt to conditions
such as superelevation and cut or fill requirements. For example, a slope subassembly has variable slopes that change automatically
depending on the depth of cut along the corridor. In fill conditions exceeding a given depth, the verge automatically widens to
include a guardrail or barrier.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
